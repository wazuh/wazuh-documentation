.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh detects Cross-Site Scripting (XSS) and Shellshock attacks by analyzing web server access logs for suspicious request patterns.

Detecting cross-site scripting (XSS) and Shellshock attacks
===========================================================

In a cross-site scripting (XSS) attack, a threat actor injects malicious scripts into a web application's pages. In a Shellshock attack (CVE-2014-6271), a threat actor places a Bash function definition in an HTTP header, such as ``User-Agent``, followed by a command. A vulnerable Bash version executes the command when processing the header.

Wazuh analyzes web server access logs to identify suspicious requests, including injection attempts and known attack patterns in URLs and query parameters. In this use case, you send `XSS <https://owasp.org/www-community/attacks/xss/>`__ and Shellshock requests from the RHEL endpoint to an Apache web server running on the Ubuntu endpoint.

Endpoints
---------

+--------------+----------------------------------------------------------------+
| Endpoint     | Role                                                           |
+==============+================================================================+
| Ubuntu 24.04 | Victim running an Apache web server.                           |
+--------------+----------------------------------------------------------------+
| RHEL 9.0     | Attacker that sends malicious HTTP requests to the web server. |
+--------------+----------------------------------------------------------------+

Configuration
-------------

.. _poc_web_attack_xss_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

#. Update the local packages and install the Apache web server:

   .. code-block:: console

      $ sudo apt update
      $ sudo apt install -y apache2

#. If the firewall is enabled, allow access to the web ports:

   .. code-block:: console

      $ sudo ufw app list
      $ sudo ufw allow 'Apache'
      $ sudo ufw status

#. Check that the Apache service is running:

   .. code-block:: console

      $ sudo systemctl status apache2

#. Append the following lines to ``/var/ossec/etc/ossec.conf`` so that the Wazuh agent monitors the Apache access logs:

   .. code-block:: xml

      <ossec_config>
        <localfile>
          <log_format>apache</log_format>
          <location>/var/log/apache2/access.log</location>
        </localfile>
      </ossec_config>

#. Restart the Wazuh agent to apply the changes:

   .. code-block:: console

      $ sudo systemctl restart wazuh-agent

.. _poc_xss_verify_data_ingestion:

Verify data ingestion
---------------------

#. From the RHEL endpoint, request the landing page. The request creates an access log event but no finding:

   .. code-block:: console

      $ curl http://<UBUNTU_IP>/

#. On the Ubuntu endpoint, check that Apache logged the request with status 200:

   .. code-block:: console

      $ sudo tail -n 1 /var/log/apache2/access.log

#. In the Wazuh dashboard, go to **Explore** > **Discover** and search for ``event.dataset: apache-access`` in the last 15 minutes. You see the request.

Attack emulation
----------------

Run the following commands on the RHEL endpoint to send an XSS request and a Shellshock request. Replace ``<UBUNTU_IP>`` with the IP address of the Ubuntu endpoint:

.. code-block:: console

   $ curl -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36" "http://<UBUNTU_IP>/index.html?q=<script>document.cookie</script>"
   $ curl -H "User-Agent: () { :; }; /bin/cat /etc/passwd" "http://<UBUNTU_IP>/"

View the findings
-----------------

You see the findings ``Cross site scripting strings - <RHEL_IP>`` and ``Shellshock attack attempt - <RHEL_IP>``.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and select the **Findings** tab.

#. Enter ``event.dataset:apache-access`` in the search bar. The finding titles are ``Cross site scripting strings - <RHEL_IP>`` and ``Shellshock attack attempt - <RHEL_IP>``, both with level high.

   .. thumbnail:: /images/poc/xss-shellshock-findings.png
      :title: XSS and Shellshock findings
      :alt: Findings tab listing the Shellshock attack attempt and Cross site scripting strings findings for the Ubuntu endpoint
      :align: center
      :width: 80%

#. Expand the finding to see details from the malicious request, such as the URL path and query.

   .. thumbnail:: /images/poc/xss-attack-finding-details.png
      :title: XSS attack finding details
      :alt: Document details of the cross-site scripting finding, including the URL path and query of the malicious request
      :align: center
      :width: 80%

For the Shellshock finding, the payload is in ``user_agent.original``.

.. thumbnail:: /images/poc/shellshock-finding-details.png
   :title: Details of the Shellshock finding
   :alt: Document details of the Shellshock finding with the payload in the user_agent.original field highlighted
   :align: center
   :width: 80%

Troubleshooting
---------------

+--------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                              | How to check it                                                                                                                                                             | If it fails                                                                                                                                                                                                                                                                                           |
+============================================+=============================================================================================================================================================================+=======================================================================================================================================================================================================================================================================================================+
| Apache logged the request                  | On the Ubuntu endpoint, run ``sudo tail -n 1 /var/log/apache2/access.log``. The line shows the attack request.                                                              | If the last line isn't the attack request, run ``systemctl is-active apache2``. If the output isn't ``active``, run ``sudo systemctl start apache2``. Redo step 2 of :ref:`Ubuntu endpoint <poc_web_attack_xss_ubuntu_endpoint>` to allow the ``Apache`` firewall profile, then run the attack again. |
+--------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The Wazuh agent reads the log              | In the Wazuh dashboard, go to **Explore** > **Discover** and search for ``wazuh.protocol.location: "/var/log/apache2/access.log"``. Events from the Ubuntu endpoint appear. | Add the ``<localfile>`` block from step 4 of :ref:`Ubuntu endpoint <poc_web_attack_xss_ubuntu_endpoint>` to ``/var/ossec/etc/ossec.conf``, then restart the Wazuh agent with ``sudo systemctl restart wazuh-agent``.                                                                                  |
+--------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Events reach Wazuh                         | In the Wazuh dashboard, go to **Explore** > **Discover** and search for ``event.dataset: apache-access`` in the last 15 minutes. The attack requests appear.                | If the previous search returns events but this one doesn't, check that the ``apache-http`` integration is enabled, as in the next row.                                                                                                                                                                |
+--------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The ``apache-http`` integration is enabled | In the Wazuh dashboard, go to **Ruleset management** > **Overview** and select the **Standard** space. ``apache-http`` shows as enabled.                                    | Enable it and run the attack again. While it's off, Wazuh drops the events without any message.                                                                                                                                                                                                       |
+--------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
