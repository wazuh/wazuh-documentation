.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Connect the Wazuh AI Assistant to Google Gemini, generate failed SSH logins, and investigate them with plain-language questions in the Proof of Concept guide.

Investigating security data with the AI Assistant
=================================================

The Wazuh dashboard includes the AI Assistant, a chat that uses an artificial intelligence (AI) model to answer security questions in plain language. You ask about agents, findings, indicators, or vulnerabilities, and the assistant queries your Wazuh data and answers with a short summary and a result table.

In this use case, you connect the AI Assistant to a Google Gemini model and generate failed SSH logins on the Ubuntu endpoint. Then you investigate them through a chain of questions and open the results in Discover. The AI Assistant is read-only. It reads data that your Wazuh dashboard user can already read, and it has no way to change any configuration, agent, or finding.

How it works
------------

The AI Assistant uses the AI provider to choose queries and write answers. The Wazuh dashboard runs every query itself.

#. You ask a question in the **Chat** tab of the AI Assistant.
#. The Wazuh dashboard sends the question to the provider, with a set of read-only query tools. The model selects a tool and its parameters.
#. The Wazuh dashboard runs the query with the permissions of your user. Findings, vulnerabilities, and indicators come from the Wazuh indexer. Agent status comes from the Wazuh manager API.
#. The Wazuh dashboard sends the provider a short summary of the result, with counts and a few sample rows. The full result stays in the Wazuh dashboard.
#. The provider writes the answer. The chat shows the answer and the full result table. Tables of Wazuh indexer data include an **Open in Discover** link.

Each query covers at most 90 days.

.. warning::

   The question and the result summary leave your environment. The summary can include hostnames, IP addresses, user names, process command lines, and finding text. Privacy mode replaces hostnames, IP addresses, user names, and command lines with placeholders, such as ``HOST_1`` and ``IP_2``, before they reach the provider. The answer in the chat shows the real values. Check that your data handling policy allows sending this data before you use a hosted provider outside a lab.

Endpoints
---------

This use case needs the Wazuh central components, one monitored Ubuntu endpoint, and the RHEL endpoint without a Wazuh agent.

+--------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| Endpoint                 | Role                                                                                                                                               |
+==========================+====================================================================================================================================================+
| Wazuh central components | You configure the AI Assistant in the Wazuh dashboard. The Wazuh dashboard needs internet access to ``https://generativelanguage.googleapis.com``. |
+--------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| Ubuntu 24.04             | Victim of the failed SSH logins. The Wazuh agent reports them, and the AI Assistant queries its findings and vulnerabilities.                      |
+--------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+
| RHEL 9.0                 | Source of the failed SSH logins.                                                                                                                   |
+--------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+

.. _poc_ai_assistant_configuration:

Configuration
-------------

Add a Google Gemini provider in the Wazuh dashboard, and let the SSH server on the Ubuntu endpoint accept passwords.

Wazuh dashboard
^^^^^^^^^^^^^^^

You need a Google Gemini API key. Log in to the Wazuh dashboard with the ``admin`` user, or with a user whose role can manage the AI Assistant settings.

.. note::

   Use a paid Gemini API key. The free tier allows only 20 requests per day, and this investigation can use them up.

#. Click **☰** to open the menu, and go to **Home** > **AI Assistant**.

   .. thumbnail:: /images/poc/ai-assistant-menu.png
      :title: AI Assistant in the menu
      :alt: Wazuh dashboard menu with the AI Assistant option under Home highlighted
      :align: center
      :width: 80%

#. Select the **Settings** tab, then the **Providers** tab, and click **Add provider**.

   .. thumbnail:: /images/poc/ai-assistant-add-provider.png
      :title: Add provider panel
      :alt: Add provider panel of the AI Assistant settings with the OpenAI-compatible provider type selected
      :align: center
      :width: 80%

#. In **Provider type**, select **OpenAI-compatible**.
#. Enter ``Gemini`` as the **Name** and your Gemini API key as the **API key**. The Wazuh dashboard stores it encrypted and never shows it again.
#. In **Endpoint URL**, click ``https://generativelanguage.googleapis.com/v1beta/openai`` in the **Examples** list, or enter it.
#. In **Model**, click ``gemini-3.5-flash-lite`` under **Suggested models**, or type it and press **Enter**.

   Both suggested models, ``gemini-3.6-flash`` and ``gemini-3.5-flash-lite``, are verified with the AI Assistant. We recommend ``gemini-3.5-flash-lite``, because ``gemini-3.6-flash`` can reach the rate limits of your API key during this investigation. Use a suggested model name, because new Google accounts reject dated names. The model must support tool calling. A model without tool calling might answer with invented data instead of your Wazuh data.

   .. thumbnail:: /images/poc/ai-assistant-provider-model.png
      :title: Endpoint URL and model of the provider
      :alt: Add provider panel with the Gemini endpoint URL and the gemini-3.5-flash-lite model selected
      :align: center
      :width: 80%

#. Click **Save & test**.

   When the connection test passes, the panel closes and the message ``Provider "Gemini" added.`` appears. The first provider that passes its test becomes the default provider. The **Status** column of the provider list shows **OK** or **Slow** and the time to the first response.

   .. thumbnail:: /images/poc/ai-assistant-provider-added.png
      :title: Provider added
      :alt: Providers list with the Gemini provider marked as default, an OK status, and the provider added message
      :align: center
      :width: 80%

#. **Optional**: Select the **Privacy & data protection** tab, turn on **Enable privacy mode by default**, and click **Save changes**.

   New conversations then start with privacy mode on. Privacy mode is off by default. **Allow users to override privacy mode from the chat page** is on by default, so you can also switch it in each conversation.

A passing test shows only that the provider answers. The test sends no Wazuh data and doesn't check tool calling. The first question in the next sections confirms that the assistant reads your data.

.. _poc_ai_assistant_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

The SSH server must accept password authentication, so that each attempt is a failed password. Ubuntu cloud images turn password authentication off.

#. Check whether the SSH server accepts passwords:

   .. code-block:: console

      $ sudo sshd -T | grep -i passwordauthentication

#. If the output is ``passwordauthentication no``, turn password authentication on and reload the SSH service:

   .. code-block:: console

      $ echo "PasswordAuthentication yes" | sudo tee /etc/ssh/sshd_config.d/01-poc-password-auth.conf
      $ sudo systemctl reload ssh
      $ sudo sshd -T | grep -i passwordauthentication

   The output of the last command is ``passwordauthentication yes``.

   .. warning::

      Password authentication makes the SSH server easier to attack. Use it only in a lab, and remove the file in :ref:`Clean up <poc_ai_assistant_clean_up>`.

You don't change the Wazuh agent configuration. The Wazuh agent reads the SSH authentication messages from the systemd journal by default. These are the same steps as in the :doc:`Detecting a brute-force attack <detect-brute-force-attack>` use case.

Generate security data
----------------------

Run a short series of failed SSH logins from the RHEL endpoint against the Ubuntu endpoint. Each attempt uses a user that doesn't exist and a wrong password. The OpenSSH client reads the password from a small helper script, so the loop runs without prompts.

#. On the RHEL endpoint, create a helper script that prints a wrong password:

   .. code-block:: console

      $ printf '#!/bin/sh\necho poc-wrong-password\n' > ~/poc-askpass.sh
      $ chmod 700 ~/poc-askpass.sh

#. Try 8 SSH logins as the ``poc-attacker`` user:

   .. code-block:: console

      $ for i in $(seq 1 8); do SSH_ASKPASS="$HOME/poc-askpass.sh" SSH_ASKPASS_REQUIRE=force ssh -o PreferredAuthentications=password -o NumberOfPasswordPrompts=1 -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR poc-attacker@<UBUNTU_IP> true; done

   Replace ``<UBUNTU_IP>`` with the IP address of the Ubuntu endpoint. Each attempt ends with ``Permission denied``.

#. Wait a few minutes for the findings to appear.

The Wazuh agent reports each failed login. Wazuh generates ``low``-severity findings with titles that start with ``Failed authentication attempt``. To run a larger attack with Hydra, see the :doc:`Detecting a brute-force attack <detect-brute-force-attack>` use case.

Investigate with the AI Assistant
---------------------------------

Ask the following questions in order, in one conversation. Each answer has a short summary and a result table. The wording of the answers varies between runs and models, but the data comes from Wazuh. The examples show result data from a lab with one Ubuntu endpoint, ``Ubuntu24``, and the RHEL endpoint at ``10.42.1.66``.

.. note::

   Replace ``<UBUNTU_AGENT_NAME>`` with the name of the Wazuh agent on the Ubuntu endpoint, such as ``Ubuntu24``. Replace ``<RHEL_IP>`` with the IP address of the RHEL endpoint.

#. Go to **Home** > **AI Assistant** and click the **Chat** tab.

   The **Privacy: Off** or **Privacy: On** switch under the message box shows the privacy mode of the conversation. Click the switch to change privacy mode for this conversation.

#. Ask about the agent status:

   .. code-block:: none

      Which agents are active?

   The answer lists the active agents, including ``<UBUNTU_AGENT_NAME>``. This question confirms that the model reads your data. If the answer names agents that you don't have, see :ref:`Troubleshooting <poc_ai_assistant_troubleshooting>`. The following table shows example rows from the result.

   +-----+----------+-------------+--------+--------+---------+
   | ID  | Agent    | IP          | Status | OS     | Version |
   +=====+==========+=============+========+========+=========+
   | 001 | Ubuntu24 | 10.42.1.248 | active | Ubuntu | v5.0.0  |
   +-----+----------+-------------+--------+--------+---------+

   Agent status comes from the :doc:`Wazuh manager API </user-manual/api/index>`, so this table has no **Open in Discover** link.

   .. thumbnail:: /images/poc/ai-assistant-active-agents.png
      :title: Active agents in the chat
      :alt: AI Assistant chat answering which agents are active, with a result table that lists the Ubuntu24 agent
      :align: center
      :width: 80%

#. Ask for the most severe recent findings:

   .. code-block:: none

      Show the high and critical findings of the last 24 hours.

   In a fresh lab, the expected result is none. The failed SSH logins are ``low``-severity findings, so they aren't in this list. In the example lab, the last 24 hours held only ``low`` and ``informational`` findings.

   .. thumbnail:: /images/poc/ai-assistant-high-critical-findings.png
      :title: High and critical findings
      :alt: AI Assistant answer that reports no high or critical findings in the last 24 hours, with a table of low-severity findings
      :align: center
      :width: 80%

#. Ask about brute-force activity:

   .. code-block:: none

      Any brute force attempts in the last hour?

   The answer counts the ``Failed authentication attempt`` findings of ``<UBUNTU_AGENT_NAME>``. Each attempt of the loop gives three of these findings, all ``low`` severity and tagged with the MITRE ATT&CK technique T1110 Brute Force. The table shows the 20 newest findings. The counts in the answer cover every matching finding in the time range. The following table shows example rows from the result.

   +-------------------------+----------+----------------------------------------------+-------+-----------------+
   | Time                    | Agent    | Title                                        | Level | Category        |
   +=========================+==========+==============================================+=======+=================+
   | 10 Dec, 09:54           | Ubuntu24 | Failed authentication attempt - poc-attacker | Low   | system-activity |
   +-------------------------+----------+----------------------------------------------+-------+-----------------+
   | 10 Dec, 09:54           | Ubuntu24 | Failed authentication attempt                | Low   | system-activity |
   +-------------------------+----------+----------------------------------------------+-------+-----------------+
   | 10 Dec, 09:54           | Ubuntu24 | Failed authentication attempt - poc-attacker | Low   | system-activity |
   +-------------------------+----------+----------------------------------------------+-------+-----------------+

   In the example lab, one run of the loop gave 24 findings: 16 titled ``Failed authentication attempt - poc-attacker`` and 8 titled ``Failed authentication attempt``. Expand a row to see the source IP address. Findings with the user in the title also show the user name, ``poc-attacker``.

   .. thumbnail:: /images/poc/ai-assistant-brute-force-findings.png
      :title: Brute-force findings
      :alt: AI Assistant answer that counts 24 brute-force findings from one source IP address, with a table of Failed authentication attempt findings
      :align: center
      :width: 80%

#. Drill down into the source of the attempts:

   .. code-block:: none

      Which source IP addresses did these failed logins come from?

   The answer names ``<RHEL_IP>`` as the only source, with the number of findings from it. The table depends on the query that the model picks. It lists either the count for each source IP address or the matching findings. The following table shows a result with counts.

   +------------+-----------+
   | KEY        | DOC_COUNT |
   +============+===========+
   | 10.42.1.66 | 24        |
   +------------+-----------+

   With privacy mode on, the provider receives a placeholder such as ``IP_1``, and the chat still shows ``<RHEL_IP>``.

   .. thumbnail:: /images/poc/ai-assistant-source-ip.png
      :title: Source of the failed logins
      :alt: AI Assistant answer that names one source IP address for all 24 failed login findings
      :align: center
      :width: 80%

#. Check the source IP address against the Wazuh threat intelligence feed:

   .. code-block:: none

      Is <RHEL_IP> a known malicious IP address?

   The answer says whether the indicator of compromise (IoC) feed lists the address. In the example lab, the feed has no match for ``10.42.1.66``. No match isn't proof that the address is safe. It means only that the feed doesn't list it.

   .. thumbnail:: /images/poc/ai-assistant-malicious-ip-check.png
      :title: Threat intelligence feed check
      :alt: AI Assistant answer that says the IP address is not present in the threat intelligence indicator feed
      :align: center
      :width: 80%

#. Ask about the vulnerabilities of the Ubuntu endpoint:

   .. code-block:: none

      Which vulnerabilities affect <UBUNTU_AGENT_NAME>?

   In a new lab, the vulnerabilities appear only after :doc:`Vulnerability detection <poc-vulnerability-detection>` loads its feed and scans the Ubuntu endpoint. If the answer is empty, wait a few minutes and ask again.

   The answer counts all the vulnerabilities of the agent by severity. The result table lists only 20 of them, in no particular order, so the most severe ones might not appear first. The following table shows the counts from the answer in the example lab.

   +---------------------+-----------------+
   | Severity            | Vulnerabilities |
   +=====================+=================+
   | Critical            | 78              |
   +---------------------+-----------------+
   | High                | 932             |
   +---------------------+-----------------+
   | Medium              | 1,129           |
   +---------------------+-----------------+
   | Low                 | 219             |
   +---------------------+-----------------+
   | No severity (``-``) | 1,220           |
   +---------------------+-----------------+

   The table columns are **Agent**, **CVE**, **Severity**, **Package**, **Version**, and **CVSS Score**.

   .. thumbnail:: /images/poc/ai-assistant-vulnerabilities.png
      :title: Vulnerabilities of the Ubuntu endpoint
      :alt: AI Assistant answer that counts the vulnerabilities of the Ubuntu24 agent by severity, with a table of CVEs
      :align: center
      :width: 80%

#. Pick one CVE ID from the table and ask about it:

   .. code-block:: none

      Tell me about <CVE_ID>. Which agents does it affect?

   Replace ``<CVE_ID>`` with a CVE ID from step 7. The answer says which agents and packages in your environment the CVE affects. It can also say what the Wazuh vulnerability feed knows about the CVE, and the two can report different scores. The following table shows the data for ``CVE-2026-99990`` in the example lab.

   +----------------------------------------------+------------+------------------------------------------+
   | Source                                       | CVSS score | Details                                  |
   +==============================================+============+==========================================+
   | ``Ubuntu24``, ``linux-aws``                  | 8.5 (High) | Version ``7.0.0-1021.22~24.04.1``, amd64 |
   +----------------------------------------------+------------+------------------------------------------+
   | ``Ubuntu24``, ``linux-image-7.0.0-1021-aws`` | 8.5 (High) | Version ``7.0.0-1021.22~24.04.1``, amd64 |
   +----------------------------------------------+------------+------------------------------------------+

   .. thumbnail:: /images/poc/ai-assistant-cve-details.png
      :title: Details of one CVE
      :alt: AI Assistant answer that says one CVE affects the Ubuntu24 agent across two packages, with a table of the affected packages
      :align: center
      :width: 80%

#. In the result table of the brute-force question, click **Open in Discover**.

   Discover opens in a new tab on the ``wazuh-findings-v5*`` index pattern. A filter labeled **AI Assistant query** holds the query of the tool. The time range is the fixed window of the query, such as the hour before you asked. Discover shows all the fields of each finding, not only the columns of the chat table.

   .. thumbnail:: /images/poc/ai-assistant-open-in-discover.png
      :title: Results in Discover
      :alt: Discover with the wazuh-findings-v5* index pattern, the AI Assistant query filter, and 24 results
      :align: center
      :width: 80%

.. _poc_ai_assistant_troubleshooting:

Troubleshooting
---------------

Run these checks when the AI Assistant answers differently than expected.

+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                         | How to check it                                                                                                                                                                                                                                                                                                                   | If it fails                                                                                                                                                                                                                                                                  |
+=======================================+===================================================================================================================================================================================================================================================================================================================================+==============================================================================================================================================================================================================================================================================+
| The failed logins are findings        | In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** > **Findings** and search for ``event.action: authentication-failure``. Each login attempt gives three findings of the Ubuntu endpoint, so the 8-attempt loop gives 24, including findings titled Failed authentication attempt without the user name. | On the Ubuntu endpoint, run ``sudo sshd -T | grep -i passwordauthentication``. If the output is ``passwordauthentication no``, complete step 2 of :ref:`Ubuntu endpoint <poc_ai_assistant_ubuntu_endpoint>`, then run the login loop from the RHEL endpoint again.           |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The Wazuh dashboard can save API keys | In the Wazuh dashboard, go to **Home** > **AI Assistant** > **Settings** > **Providers** and click **Add provider**. The panel doesn't show the **An encryption key is required to save API keys** warning.                                                                                                                       | The Wazuh dashboard package generates the ``wazuh_ai_assistant.encryptionKey`` key in its keystore. If the key is missing, see the :ref:`AI Assistant section of the Wazuh dashboard configurations <dashboard_configurations_ai_assistant>`.                                |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The connection test passes            | In the Wazuh dashboard, go to **Home** > **AI Assistant** > **Settings** > **Providers**. The **Status** column of the ``Gemini`` provider shows **OK** or **Slow**.                                                                                                                                                              | For **Failed** or **Could not verify**, expand the provider row and read **Reason**. Check the API key, the **OpenAI-compatible** provider type, the endpoint URL ``https://generativelanguage.googleapis.com/v1beta/openai``, and internet access from the Wazuh dashboard. |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The model name isn't dated            | In the Wazuh dashboard, go to **Home** > **AI Assistant** > **Settings** > **Providers**. The **Model** of the ``Gemini`` provider is a suggested model, such as ``gemini-3.5-flash-lite``.                                                                                                                                       | Set **Model** to ``gemini-3.5-flash-lite``. A dated Gemini model name fails on new Google accounts.                                                                                                                                                                          |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Gemini isn't overloaded               | In the Wazuh dashboard, go to **Home** > **AI Assistant** and select the **Chat** tab. The chat doesn't show ``Provider unavailable (HTTP 503) — retrying`` or ``The AI provider stopped responding.``, and the connection test doesn't show ``No response within 30 s`` or ``Provider responded with HTTP 503``.                 | Gemini answers with HTTP 503 when it is overloaded. Wait and ask again, or switch to another provider.                                                                                                                                                                       |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The daily quota isn't used up         | In the **Chat** tab of the AI Assistant, the chat doesn't show ``The AI provider rejected this request due to rate limits``.                                                                                                                                                                                                      | Wait a minute and ask again. If the error stays, set **Model** to the other suggested model, or use a paid Gemini API key. The free tier allows only 20 requests per day.                                                                                                    |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Your user can use the AI Assistant    | In the **Chat** tab of the AI Assistant, the answer shows no error about permissions.                                                                                                                                                                                                                                             | Your role lacks the AI Assistant permissions. Log in to the Wazuh dashboard with the ``admin`` user, or add the cluster permissions ``plugin:wazuh/ai_assistant/settings/read`` and ``cluster:admin/opendistro/ism/policy/get`` to your role so that you can chat. See       |
|                                       |                                                                                                                                                                                                                                                                                                                                   | :ref:`AI Assistant permissions <dashboard_configurations_ai_assistant_permissions>`.                                                                                                                                                                                         |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The model reads your data             | In the **Chat** tab of the AI Assistant, ask ``Which agents are active?``. The answer matches **Agents management** > **Summary**.                                                                                                                                                                                                | An answer with invented agents or findings means that the model calls no tools. Set **Model** to a verified model, such as ``gemini-3.5-flash-lite``.                                                                                                                        |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The time range covers the attack      | In the **Chat** tab of the AI Assistant, the time range of the answer includes the time you ran the login loop on the RHEL endpoint.                                                                                                                                                                                              | Ask again for a longer time range, such as the last 24 hours.                                                                                                                                                                                                                |
+---------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Agent status comes from the Wazuh manager API, so its table has no **Open in Discover** link. Tables of Wazuh indexer data show the link only when a matching index pattern exists.

.. _poc_ai_assistant_clean_up:

Clean up
--------

Restore your lab snapshot, or complete these steps.

#. In **Home** > **AI Assistant** > **Settings** > **Providers**, open the actions menu of the ``Gemini`` provider, select **Delete**, and click **Delete** to confirm.

   The Wazuh dashboard deletes the provider with its stored API key.

#. If you turned on **Enable privacy mode by default**, turn it off on the **Privacy & data protection** tab and click **Save changes**.
#. In the **Chat** tab, open the menu of the conversation, select **Delete conversation**, and click **Delete** to confirm.

   The Wazuh indexer also deletes saved conversations after 7 days by default.

#. On the Ubuntu endpoint, remove the SSH password authentication file if you created it, and reload the SSH service:

   .. code-block:: console

      $ sudo rm -f /etc/ssh/sshd_config.d/01-poc-password-auth.conf
      $ sudo systemctl reload ssh

#. On the RHEL endpoint, delete the helper script:

   .. code-block:: console

      $ rm -f ~/poc-askpass.sh
