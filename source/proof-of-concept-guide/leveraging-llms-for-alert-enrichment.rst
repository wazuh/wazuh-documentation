.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to remove a known malicious file with Wazuh Active Response and add a large language model (LLM) explanation of the event as a finding.

Enriching Wazuh findings with an LLM
====================================

A finding that a file matches a known malicious hash tells you what happened, but not what the file is or what to do next. A large language model (LLM) can add a short explanation for the analyst. In Wazuh 5.0, you call external services from an :doc:`Active Response </user-manual/capabilities/active-response/index>` script, because the Wazuh manager has no integration daemon.

In this use case, you build on the :doc:`Detecting and removing a known malicious file <detect-known-malicious-file>` use case. Wazuh generates the ``Malicious hash detected`` finding for the EICAR test file on the Ubuntu endpoint. An Active Response monitor triggers a custom script on the endpoint. The script removes the file, asks an LLM to explain the threat, and writes the answer to a log file. A custom decoder and rule turn that log line into a finding.

How it works
------------

The response runs in the following order.

#. File integrity monitoring (FIM) reports the new file. Wazuh generates the ``Malicious hash detected`` finding when the file hash matches the Wazuh Cyber Threat Intelligence (CTI) indicator of compromise (IoC) feed.

#. An Active Response monitor checks the findings every minute and triggers the ``llm_enrichment`` Active Response for each new match.

#. The Wazuh manager delivers the response to the Wazuh agent. The agent runs the ``llm-enrich`` script with the finding as JSON on its standard input.

#. The script checks the file hash, removes the file, and sends the file path and hash to an OpenAI-compatible chat completions API.

#. The script writes the answer as one JSON line to ``/var/ossec/logs/llm-enrichment.log``, and the Wazuh agent forwards the line.

#. A custom decoder normalizes the line, and the ``llm_enrichment_detector`` detector generates a finding that carries the LLM answer in ``message``.

   .. warning::

      The script sends the file path and the SHA-256 hash to the LLM provider. It doesn't send the file content. Check that your data handling policy allows sending this data before you use the script outside a lab.

Endpoints
---------

This use case needs one monitored Ubuntu endpoint with the Wazuh agent installed and internet access to the LLM provider.

+--------------+------------------------------------------------------------------------------------------------+
| Endpoint     | Role                                                                                           |
+==============+================================================================================================+
| Ubuntu 24.04 | FIM monitors ``/root``, where you create the EICAR file. The Active Response script runs here. |
+--------------+------------------------------------------------------------------------------------------------+

Configuration
-------------

Configure FIM, the script, and log collection on the Ubuntu endpoint. Then create the detection content and the response in the Wazuh dashboard.

.. _poc_leveraging_llms_for_alert_enrichment_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

You need an API key for an OpenAI-compatible chat completions API. The script uses only the Python 3 standard library, and Ubuntu 24.04 includes Python 3.

#. Complete the Configuration steps of the :doc:`File integrity monitoring <poc-file-integrity-monitoring>` use case on the Ubuntu endpoint, so FIM monitors ``/root`` with who-data.

#. Store the API key in a file that only the root user can read:

   .. code-block:: console

      $ sudo sh -c 'umask 077; echo "<OPENAI_API_KEY>" > /var/ossec/etc/openai.key'
      $ sudo ls -l /var/ossec/etc/openai.key

   Replace ``<OPENAI_API_KEY>`` with your API key. The output starts with ``-rw-------`` and shows ``root root`` as the owner and group.

#. Create the ``/var/ossec/active-response/bin/llm-enrich`` script with the following content:

   .. note::

      This script is an example for a lab environment. Review, test, and adapt it to your environment before you use it in production.

   .. code-block:: python

      #!/usr/bin/python3
      # Wazuh Active Response: remove a known malicious file and explain it with an LLM.
      import datetime
      import hashlib
      import json
      import os
      import sys
      import urllib.request

      API_URL = "https://api.openai.com/v1/chat/completions"
      MODEL = "<OPENAI_MODEL>"
      KEY_FILE = "/var/ossec/etc/openai.key"
      OUT_LOG = "/var/ossec/logs/llm-enrichment.log"
      TIMEOUT = 30


      def file_sha256(path):
          digest = hashlib.sha256()
          with open(path, "rb") as handle:
              for block in iter(lambda: handle.read(65536), b""):
                  digest.update(block)
          return digest.hexdigest()


      def ask_llm(path, sha256):
          with open(KEY_FILE) as handle:
              key = handle.read().strip()
          prompt = (
              f"A file with SHA-256 hash {sha256} was found at {path} on a Linux server. "
              "It matches a known indicator of compromise. In three sentences or fewer, "
              "say what the file is likely to be, how risky it is, and what a security "
              "analyst must check next."
          )
          body = {
              "model": MODEL,
              "messages": [
                  {"role": "system", "content": "You are a concise security analyst."},
                  {"role": "user", "content": prompt},
              ],
          }
          request = urllib.request.Request(
              API_URL,
              data=json.dumps(body).encode(),
              headers={"Content-Type": "application/json", "Authorization": "Bearer " + key},
          )
          with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
              answer = json.load(response)
          return answer["choices"][0]["message"]["content"].strip()


      def main():
          # Read one line only. wazuh-execd keeps standard input open after it.
          message = json.loads(sys.stdin.readline())
          if message.get("command") != "enable":
              return
          file_info = message.get("file", {})
          path = file_info.get("path")
          sha256 = str(file_info.get("hash", {}).get("sha256", "")).lower()
          # Act only on a file that still exists and still has the flagged hash.
          if not path or not sha256 or not os.path.isfile(path):
              return
          if file_sha256(path) != sha256:
              return
          os.remove(path)
          record = {
              "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "program": "llm-enrich",
              "file_path": path,
              "file_sha256": sha256,
              "file_removed": True,
              "llm_model": MODEL,
          }
          try:
              record["llm_summary"] = ask_llm(path, sha256)
              record["llm_status"] = "success"
          except Exception as error:
              record["llm_summary"] = "LLM request failed: " + str(error)
              record["llm_status"] = "error"
          with open(OUT_LOG, "a") as log:
              log.write(json.dumps(record) + "\n")


      if __name__ == "__main__":
          main()

   Replace ``<OPENAI_MODEL>`` with a chat model that your API key can use. To use another OpenAI-compatible provider, change ``API_URL``. For example, to use Google Gemini, set ``API_URL`` to ``https://generativelanguage.googleapis.com/v1beta/openai/chat/completions``, store an API key from Google AI Studio, and replace ``<OPENAI_MODEL>`` to a Gemini model such as ``gemini-3.5-flash-lite``.

#. Set the owner and permissions of the script:

   .. code-block:: console

      $ sudo chown root:wazuh /var/ossec/active-response/bin/llm-enrich
      $ sudo chmod 750 /var/ossec/active-response/bin/llm-enrich

#. Create the log file that the script writes to:

   .. code-block:: console

      $ sudo touch /var/ossec/logs/llm-enrichment.log

#. Add the following configuration inside the ``<ossec_config>`` block of ``/var/ossec/etc/ossec.conf`` to collect the log file:

   .. code-block:: xml

      <localfile>
        <log_format>json</log_format>
        <location>/var/ossec/logs/llm-enrichment.log</location>
      </localfile>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

The script reads one line from its standard input and writes nothing to its standard output. A stateless Active Response needs no ``check_keys`` exchange. The ``wazuh-execd`` process runs one response at a time, so ``TIMEOUT`` limits how long a slow API call delays other responses.

Wazuh dashboard
^^^^^^^^^^^^^^^

You create a custom integration, two decoders, and a rule in the Draft space and promote them to the Custom space. Then you create the detector, the Active Response, and the monitor that runs it. See :doc:`Spaces </user-manual/data-analysis/space>`.

Create the integration
~~~~~~~~~~~~~~~~~~~~~~

The custom integration groups your decoders and rule and gives the detector a name to select.

#. Go to **Ruleset management** > **Overview** and select the Draft space.

#. In the integrations table, click **Actions** and select **Create**.

   .. thumbnail:: /images/poc/llm-enrichment-integration-actions.png
      :title: Create integration action
      :alt: Overview page of the Draft space with the Actions menu open and the Create option highlighted
      :align: center
      :width: 80%

#. Enter ``llm_enrichment`` as the **Title**, select **System Activity** as the **Category**, and enter your name as the **Author**.

   .. thumbnail:: /images/poc/llm-enrichment-create-integration.png
      :title: Create integration form
      :alt: Create integration form with the llm_enrichment title, the System Activity category, and the author filled in
      :align: center
      :width: 80%

#. Click **Create integration**.

.. _poc_leveraging_llms_for_alert_enrichment_create_the_decoders:

Create the decoders
~~~~~~~~~~~~~~~~~~~

The first decoder is a copy of the Wazuh message root decoder, ``decoder/core-wazuh-message/0``. Its check lets only events from the enrichment log enter the ``llm_enrichment`` integration. The second decoder normalizes the log line.

.. note::

   If the Draft space already has a ``decoder/core-wazuh-message/0`` decoder from another use case, skip step 2. A second decoder with this name makes the promotion fail with ``Resource with name 'decoder/core-wazuh-message/0' and type 'decoder' already exists``. Instead, edit the existing decoder and add ``|llm-enrichment[.]log$`` to the regular expression of its ``check``. For example, with this use case and the SUID backdoor use case, the check is ``regex_match($wazuh.protocol.location, 'llm-enrichment[.]log$|^suid-sgid-scan$')``.

#. Go to **Ruleset management** > **Decoders**, select the Draft space, and select **Actions** > **Create**.

#. Switch to the YAML editor, select the ``llm_enrichment`` integration, enter the following decoder, and click **Create decoder**:

   .. code-block:: yaml

      name: "decoder/core-wazuh-message/0"
      metadata:
        author: "Wazuh, Inc."
        date: "2026-06-10T19:32:11Z"
        description: "Base decoder to process Wazuh message format, parses location part\
          \ and enriches the events that comes from a Wazuh agent with the host information."
        documentation: ""
        modified: "2026-06-10T19:32:11Z"
        references:
        - "https://documentation.wazuh.com/"
        supports: []
        title: "Wazuh message decoder"
      check: "regex_match($wazuh.protocol.location, 'llm-enrichment[.]log$')"
      normalize:
      - map:
        - _tmp_json: "parse_json($event.original)"
      enabled: true

   .. thumbnail:: /images/poc/llm-enrichment-root-decoder-yaml.png
      :title: Root decoder in the YAML editor
      :alt: Create decoder page with the decoder/core-wazuh-message/0 decoder in the YAML editor
      :align: center
      :width: 80%

#. Select **Actions** > **Create** again, and create the following decoder the same way, in the ``llm_enrichment`` integration:

   .. code-block:: yaml

      name: "decoder/llm-enrichment/0"
      metadata:
        author: "Custom"
        date: "2026-12-02T00:00:00Z"
        description: "Decoder for the JSON lines that the llm-enrich Active Response script writes."
        documentation: ""
        modified: "2026-12-02T00:00:00Z"
        references:
        - ""
        supports: []
        title: "LLM enrichment decoder"
      parents:
      - "decoder/core-wazuh-message/0"
      check:
      - _tmp_json.program: "llm-enrich"
      normalize:
      - map:
        - event.category: "array_append(file)"
        - event.type: "array_append(deletion)"
        - event.action: "llm-enrichment"
        - event.dataset: "llm-enrichment"
        - event.kind: "event"
        - file.path: "$_tmp_json.file_path"
        - file.hash.sha256: "$_tmp_json.file_sha256"
        - message: "$_tmp_json.llm_summary"
      - check:
        - _tmp_json.llm_status: "success"
        map:
        - event.outcome: "success"
      - check:
        - _tmp_json.llm_status: "error"
        map:
        - event.outcome: "failure"
      enabled: true

   .. thumbnail:: /images/poc/llm-enrichment-decoder-yaml.png
      :title: LLM enrichment decoder in the YAML editor
      :alt: Create decoder page with the decoder/llm-enrichment/0 decoder in the YAML editor
      :align: center
      :width: 80%

Create the rule
~~~~~~~~~~~~~~~

The rule generates a finding for each enrichment line. The finding title names the removed file.

#. Go to **Ruleset management** > **Rules**, select the Draft space, and select **Actions** > **Create**.

#. Switch to the YAML editor, select the ``llm_enrichment`` integration, enter the following rule, and click **Create rule**:

   .. code-block:: yaml

      logsource:
        product: llm_enrichment
      tags: []
      falsepositives: []
      level: medium
      status: experimental
      enabled: true
      detection:
        condition: selection
        selection:
          event.dataset:
            - llm-enrichment
      metadata:
        title: LLM analysis of removed malicious file - {{file.path}}
        author: Custom
        description: >-
          Records the removal of a known malicious file by Active Response and the
          explanation of the threat returned by an LLM.
        references:
          - ''
        documentation: ''
        supports:
          - ''

The ``logsource.product`` value must equal the integration title, ``llm_enrichment``.

.. thumbnail:: /images/poc/llm-enrichment-rule-yaml.png
   :title: Rule in the YAML editor
   :alt: Create rule page with the llm_enrichment rule in the YAML editor
   :align: center
   :width: 80%

.. _poc_leveraging_llms_for_alert_enrichment_set_the_root_decoder_and_promote_the_content:

Set the root decoder and promote the content
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Detectors run your rules only from the Custom space, so you promote the content twice.

#. Go to **Ruleset management** > **Overview**, select the Draft space, and select **Space actions** > **Edit**.

   .. thumbnail:: /images/poc/llm-enrichment-space-actions-edit.png
      :title: Space actions menu
      :alt: Overview page of the Draft space with the Space actions menu open and the Edit option highlighted
      :align: center
      :width: 80%

#. Check that **Status** is **Enabled**, select ``decoder/core-wazuh-message/0`` in the **Root decoder** field, and click **Save**.

   .. thumbnail:: /images/poc/llm-enrichment-edit-draft-space.png
      :title: Root decoder of the Draft space
      :alt: Edit Draft panel with the Wazuh message decoder selected in the Root decoder field
      :align: center
      :width: 80%

#. Select **Space actions** > **Promote**, click **Promote**, type ``promote`` in the confirmation dialog box, and click **Promote** to move the content to the Test space.

   .. thumbnail:: /images/poc/llm-enrichment-promote-menu.png
      :title: Promote option of the Draft space
      :alt: Overview page of the Draft space with the Promote option of the Space actions menu highlighted
      :align: center
      :width: 80%

   .. thumbnail:: /images/poc/llm-enrichment-promote-page.png
      :title: Promote page of the Draft space
      :alt: Promote page listing the integration, decoders, and rule to move from the Draft space to the Test space
      :align: center
      :width: 80%

   .. thumbnail:: /images/poc/llm-enrichment-promote-dialog.png
      :title: Promotion to the Test space
      :alt: Promote to test space dialog box with promote typed in the confirmation field
      :align: center
      :width: 80%

#. Select the Test space, select **Space actions** > **Promote**, and confirm the promotion to move the content to the Custom space.

   .. thumbnail:: /images/poc/llm-enrichment-promote-test-menu.png
      :title: Promote option of the Test space
      :alt: Overview page of the Test space with the Promote option of the Space actions menu highlighted
      :align: center
      :width: 80%

   .. thumbnail:: /images/poc/llm-enrichment-promote-test-page.png
      :title: Promote page of the Test space
      :alt: Promote page listing the integration, decoders, and rule to move from the Test space to the Custom space
      :align: center
      :width: 80%

   .. thumbnail:: /images/poc/llm-enrichment-promote-test-dialog.png
      :title: Promotion to the Custom space
      :alt: Promote to custom space dialog box with promote typed in the confirmation field
      :align: center
      :width: 80%

#. Wait a few minutes for the changes to apply to events.

.. _poc_leveraging_llms_for_alert_enrichment_create_the_detector:

Create the detector
~~~~~~~~~~~~~~~~~~~

The detector runs your rule on the enrichment events and creates the findings.

#. Go to **Ruleset management** > **Detectors** and click **Create detector**.

#. Enter ``llm_enrichment_detector`` as the **Name** and select ``wazuh-events-v5-system-activity`` from the **Select indexes/aliases** drop-down list, in the **Data source** section.

#. In the **Rules** section, change the space to Custom and select ``llm_enrichment`` from the **Integration** drop-down list.

   .. thumbnail:: /images/poc/llm-enrichment-detector-config.png
      :title: Detector configuration
      :alt: Create detector page with the llm_enrichment_detector name, the data source, and the Custom space and llm_enrichment integration selected
      :align: center
      :width: 80%

#. Click **Create detector**.

Create the Active Response
~~~~~~~~~~~~~~~~~~~~~~~~~~

The Active Response tells the Wazuh agent which script to run.

#. Go to **Explore** > **Active Responses** and click **Create active response**.

#. Fill in the following fields.

   +-------------+------------------------------------------------------------+
   | Field       | Value                                                      |
   +=============+============================================================+
   | Name        | ``llm_enrichment``                                         |
   +-------------+------------------------------------------------------------+
   | Description | Removes a known malicious file and explains it with an LLM |
   +-------------+------------------------------------------------------------+
   | Executable  | ``llm-enrich``                                             |
   +-------------+------------------------------------------------------------+
   | Type        | Stateless                                                  |
   +-------------+------------------------------------------------------------+
   | Location    | Local                                                      |
   +-------------+------------------------------------------------------------+

   .. thumbnail:: /images/poc/llm-enrichment-active-response-form.png
      :title: Active Response form
      :alt: Create active response page with the llm_enrichment name, the llm-enrich executable, the Stateless type, and the Local location
      :align: center
      :width: 80%

#. Click **Create**.

Create the Active Response monitor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The monitor matches the ``Malicious hash detected`` findings by their rule ID. You read the rule ID from a test finding. The monitor editor offers the ``wazuh.rule.id`` field only after such a finding exists.

#. On the Ubuntu endpoint, create the EICAR test file in ``/root``:

   .. code-block:: console

      $ sudo su
      # echo 'WDVPIVAlQEFQWzRcUFpYNTQoUF4pN0NDKTd9JEVJQ0FSLVNUQU5EQVJELUFOVElWSVJVUy1URVNULUZJTEUhJEgrSCo=' | base64 -d > /root/eicar.com
      # exit

#. Wait a few minutes, then go to **Threat intelligence** > **Threat Hunting**, select the **Findings** tab, and add the filter ``file.hash.sha256: "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"``.

   .. thumbnail:: /images/poc/llm-enrichment-ioc-findings.png
      :title: Findings of the EICAR test file
      :alt: Findings tab filtered by the SHA-256 hash of the EICAR file, with a Malicious hash detected finding highlighted
      :align: center
      :width: 80%

#. Expand the ``Malicious hash detected`` finding and copy the value of ``wazuh.rule.id``.

   .. thumbnail:: /images/poc/llm-enrichment-ioc-finding-details.png
      :title: Details of the Malicious hash detected finding
      :alt: Document details of the Malicious hash detected finding with the wazuh.rule.id and wazuh.rule.title fields highlighted
      :align: center
      :width: 80%

   The finding also carries ``file.path`` and ``file.hash.sha256``, which the script reads.

#. Delete the test file on the Ubuntu endpoint:

   .. code-block:: console

      $ sudo rm /root/eicar.com

#. Wait about 2 minutes before you create the monitor, so the findings of the deletion are already indexed.

   Otherwise, the monitor responds to them and removes the test file of the next section early.

#. Go to **Explore** > **Alerting**, select the **Monitors** tab, and click **Create monitor**.

#. Fill in the following fields.

   +-------------------------+----------------------------------------+
   | Field                   | Value                                  |
   +=========================+========================================+
   | Monitor name            | ``malicious_file_llm_monitor``         |
   +-------------------------+----------------------------------------+
   | Monitor type            | Active Response monitor                |
   +-------------------------+----------------------------------------+
   | Monitor defining method | Visual editor                          |
   +-------------------------+----------------------------------------+
   | Frequency               | By interval                            |
   +-------------------------+----------------------------------------+
   | Run every               | 1 Minute(s)                            |
   +-------------------------+----------------------------------------+
   | Index                   | ``wazuh-findings-v5-system-activity``  |
   +-------------------------+----------------------------------------+
   | Query name              | ``malicious_file_llm_query``           |
   +-------------------------+----------------------------------------+
   | Field                   | ``wazuh.rule.id`` is ``<IOC_RULE_ID>`` |
   +-------------------------+----------------------------------------+

   Replace ``<IOC_RULE_ID>`` with the ``wazuh.rule.id`` value you copied. Match the rule ID, not ``wazuh.integration.name``. The finding carries the integration of the FIM event, ``wazuh-fim``, not ``wazuh-ioc``.

   .. thumbnail:: /images/poc/llm-enrichment-monitor-form.png
      :title: Monitor details
      :alt: Create monitor page with the monitor name, the Active Response monitor type, the visual editor, the schedule, and the index filled in
      :align: center
      :width: 80%

   .. thumbnail:: /images/poc/llm-enrichment-monitor-query-trigger.png
      :title: Query and trigger of the monitor
      :alt: Query and Triggers sections of the monitor with the query name, the wazuh.rule.id field, and the trigger name filled in
      :align: center
      :width: 80%

#. In the **Triggers** section, click **Add trigger** and fill in the following fields.

   +-------------------------+--------------------------------+
   | Field                   | Value                          |
   +=========================+================================+
   | Trigger name            | ``malicious_file_llm_trigger`` |
   +-------------------------+--------------------------------+
   | Severity level          | 1 (Highest)                    |
   +-------------------------+--------------------------------+
   | Specify queries or tags | ``malicious_file_llm_query``   |
   +-------------------------+--------------------------------+

#. In the **Actions** subsection, click **Add active response**, enter ``malicious_file_llm_action`` as the **Action name**, and select ``llm_enrichment`` as the **Active response**.

   .. thumbnail:: /images/poc/llm-enrichment-monitor-action.png
      :title: Active response of the monitor
      :alt: Actions section of the trigger with the malicious_file_llm_action action and the llm_enrichment active response selected
      :align: center
      :width: 80%

#. Click **Create**.

Test the configuration
----------------------

Create the EICAR test file again. This time, the Active Response removes it and adds the LLM explanation.

#. On the Ubuntu endpoint, create the EICAR test file in ``/root``:

   .. code-block:: console

      $ sudo su
      # echo 'WDVPIVAlQEFQWzRcUFpYNTQoUF4pN0NDKTd9JEVJQ0FSLVNUQU5EQVJELUFOVElWSVJVUy1URVNULUZJTEUhJEgrSCo=' | base64 -d > /root/eicar.com
      # exit

#. Wait a few minutes, then check that the file is gone:

   .. code-block:: console

      $ sudo ls /root/eicar.com

   The output is ``ls: cannot access '/root/eicar.com': No such file or directory``.

#. Print the line that the script wrote:

   .. code-block:: console

      $ sudo tail -n 1 /var/ossec/logs/llm-enrichment.log

The line has ``"llm_status": "success"`` and the LLM answer in ``llm_summary``.

The response takes a few minutes. The detector writes the IoC finding within one or two minutes, and the monitor runs every minute. The Wazuh manager reads new responses every 30 seconds, and the Wazuh agent receives them at its next keep-alive, every 10 seconds by default.

View the findings
-----------------

The test file generates findings for its creation, the hash match, its removal, and the LLM analysis.

You see these findings for the test file:

-  ``Wazuh FIM - File created - /root/eicar.com``
-  ``Malicious hash detected - <SHA256> <MD5>``, for the creation and again for the deletion. Here, ``<SHA256>`` and ``<MD5>`` are the SHA-256 and MD5 hashes of ``eicar.com``.
-  ``Wazuh FIM - File deleted - /root/eicar.com``, after the script removes the file
-  ``LLM analysis of removed malicious file - /root/eicar.com``

.. thumbnail:: /images/poc/llm-enrichment-findings-list.png
   :title: Findings for the test file
   :alt: Findings tab listing the findings of the EICAR test file, including the LLM analysis finding
   :align: center
   :width: 80%

The monitor also responds to the deletion finding, but the script finds no file and exits without calling the API.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``event.dataset: llm-enrichment`` in the search bar and click **Update**.

   .. thumbnail:: /images/poc/llm-enrichment-findings-filter.png
      :title: LLM enrichment finding
      :alt: Findings tab filtered by event.dataset llm-enrichment, showing the LLM analysis finding
      :align: center
      :width: 80%

#. Expand the ``LLM analysis of removed malicious file - /root/eicar.com`` finding and read the LLM explanation in the ``message`` field.

The finding also carries ``file.path`` and ``file.hash.sha256``, so you can pivot from it to the ``Malicious hash detected`` finding. If the API call fails, the finding still appears with ``event.outcome: failure``, and ``message`` holds the error.

.. thumbnail:: /images/poc/llm-enrichment-finding-details.png
   :title: Details of the LLM enrichment finding
   :alt: Document details of the LLM enrichment finding with the message field highlighted
   :align: center
   :width: 80%

Troubleshooting
---------------

Run these checks when the expected findings don't appear.

+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                               | How to check it                                                                                                                                                                                                                                                                                | If it fails                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
+=============================================+================================================================================================================================================================================================================================================================================================+======================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================+
| The IoC finding exists                      | In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting**, select the **Findings** tab, and add the filter ``file.hash.sha256: "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"``. The ``Malicious hash detected`` finding for ``/root/eicar.com`` appears. | Check that FIM monitors ``/root`` with who-data, as in step 1 of :ref:`Ubuntu endpoint <poc_leveraging_llms_for_alert_enrichment_ubuntu_endpoint>`. Then check the troubleshooting table of the :doc:`Detecting and removing a known malicious file <detect-known-malicious-file>` use case. On a new deployment, the IoC data can take about 15 minutes to load. Wait, then create the EICAR test file again.                                                                                       |
+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The monitor sent the response               | In the Wazuh dashboard, go to **Explore** > **Discover** and select the ``wazuh-active-responses*`` index pattern. A document with ``wazuh.active_response.name: llm_enrichment`` is listed.                                                                                                   | In **Explore** > **Alerting** > **Monitors**, check that ``malicious_file_llm_monitor`` is enabled and that its **Field** is ``wazuh.rule.id`` with the rule ID you copied from the ``Malicious hash detected`` finding, not ``wazuh.integration.name``. In **Explore** > **Active Responses**, check that ``llm_enrichment`` has ``llm-enrich`` as **Executable**.                                                                                                                                  |
+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The Wazuh agent ran the script              | On the Ubuntu endpoint, run ``sudo grep llm-enrich /var/ossec/logs/ossec.log``. The output has no ``(1311): Invalid command name`` error.                                                                                                                                                      | The error means that the script is missing or has the wrong permissions. Create ``/var/ossec/active-response/bin/llm-enrich`` as in step 3 of :ref:`Ubuntu endpoint <poc_leveraging_llms_for_alert_enrichment_ubuntu_endpoint>`, run the ``chown`` and ``chmod`` commands of step 4, and create the EICAR test file again.                                                                                                                                                                           |
+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The script exited correctly                 | On the Ubuntu endpoint, run ``sudo grep llm-enrich /var/ossec/logs/ossec.log``. The output has no ``Active response command 'active-response/bin/llm-enrich' reported failure`` warning.                                                                                                       | Check that the script matches step 3 of :ref:`Ubuntu endpoint <poc_leveraging_llms_for_alert_enrichment_ubuntu_endpoint>`, with ``<OPENAI_MODEL>`` replaced, and that ``/var/ossec/logs/llm-enrichment.log`` exists, as in step 5. Then create the EICAR test file again.                                                                                                                                                                                                                            |
+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The API call worked                         | On the Ubuntu endpoint, run ``sudo tail -n 1 /var/ossec/logs/llm-enrichment.log``. The line has ``"llm_status": "success"`` and the LLM answer in ``llm_summary``.                                                                                                                             | If ``llm_status`` is ``error``, ``llm_summary`` holds the error, such as an invalid key or model. Store the key again as in step 2 of :ref:`Ubuntu endpoint <poc_leveraging_llms_for_alert_enrichment_ubuntu_endpoint>`, or fix ``MODEL`` or ``API_URL`` in the script, then create the EICAR test file again. The finding still appears with ``event.outcome: failure``.                                                                                                                            |
+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The Wazuh agent forwards the enrichment log | In the Wazuh dashboard, go to **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern, and search for ``wazuh.protocol.location: "/var/ossec/logs/llm-enrichment.log"``. Events from the Ubuntu endpoint appear.                                                             | Add the ``<localfile>`` block from step 6 of :ref:`Ubuntu endpoint <poc_leveraging_llms_for_alert_enrichment_ubuntu_endpoint>` to ``/var/ossec/etc/ossec.conf``, run ``sudo systemctl restart wazuh-agent``, and create the EICAR test file again.                                                                                                                                                                                                                                                   |
+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The assets are in the Custom space          | In the Wazuh dashboard, go to **Ruleset management** > **Decoders** and **Ruleset management** > **Rules** and select the **Custom** space. The ``decoder/core-wazuh-message/0`` and ``decoder/llm-enrichment/0`` decoders and the ``llm_enrichment`` rule are listed.                         | Set ``decoder/core-wazuh-message/0`` as the **Root decoder** of the Draft space and promote the content twice, as in :ref:`Set the root decoder and promote the content <poc_leveraging_llms_for_alert_enrichment_set_the_root_decoder_and_promote_the_content>`. If the promotion fails with ``Resource with name 'decoder/core-wazuh-message/0' and type 'decoder' already exists``, follow the note in :ref:`Create the decoders <poc_leveraging_llms_for_alert_enrichment_create_the_decoders>`. |
+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The detector is active                      | In the Wazuh dashboard, go to **Ruleset management** > **Detectors**. ``llm_enrichment_detector`` shows as active.                                                                                                                                                                             | Create the detector as in :ref:`Create the detector <poc_leveraging_llms_for_alert_enrichment_create_the_detector>`, with the ``wazuh-events-v5-system-activity`` index and the ``llm_enrichment`` integration from the **Custom** space.                                                                                                                                                                                                                                                            |
+---------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or complete these steps.

#. Go to **Explore** > **Alerting** > **Monitors** and delete the ``malicious_file_llm_monitor`` monitor.

   The monitor's alerts stay in the **Alerts** list as active after you delete the monitor.

#. Go to **Ruleset management** > **Detectors** and delete ``llm_enrichment_detector``.

#. On the Ubuntu endpoint, delete the script, the API key file, and the log file:

   .. code-block:: console

      $ sudo rm -f /var/ossec/active-response/bin/llm-enrich /var/ossec/etc/openai.key /var/ossec/logs/llm-enrichment.log

#. Remove the ``<localfile>`` block you added to ``/var/ossec/etc/ossec.conf`` and restart the Wazuh agent.

#. Go to **Explore** > **Active Responses** and delete ``llm_enrichment``.

#. Go to **Ruleset management**, select the Draft space, and delete the ``llm_enrichment`` rule and the ``decoder/llm-enrichment/0`` decoder.

#. If no other use case uses ``decoder/core-wazuh-message/0``, clear the **Root decoder** field in **Space actions** > **Edit**, click **Save anyway** in the **Space still has normalization resources** dialog box, and then delete the decoder.

   The Draft space doesn't let you delete its root decoder. If another use case uses the decoder, edit its ``check`` and remove only the ``llm-enrichment[.]log$`` alternative and its ``|`` separator.

#. Delete the ``llm_enrichment`` integration, unless it still holds the shared ``decoder/core-wazuh-message/0`` decoder.

   An integration that still has decoders, rules, or KVDBs can't be deleted.

#. Promote the Draft space to the Test space, and the Test space to the Custom space.
