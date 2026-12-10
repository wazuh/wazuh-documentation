.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to detect SSH and RDP brute-force attacks with Wazuh and count the failures with an Alerting monitor in the Proof of Concept guide.

Detecting a brute-force attack
==============================

Threat actors try multiple passwords against SSH on Linux endpoints and RDP on Windows endpoints to get access. Wazuh 5.0 generates at least one finding for each failed login. A monitor of the Wazuh indexer :doc:`Alerting plugin </user-manual/wazuh-indexer/modules/alerting>` then counts the failures from each address and raises a monitor alert when they pass a threshold.

In this use case, you run `Hydra <https://github.com/vanhauser-thc/thc-hydra>`__ from the RHEL endpoint against SSH on the Ubuntu endpoint and RDP on the Windows Server endpoint. Then you check the findings for each attempt and the monitor alert for the attack.

.. note::

   Wazuh 5.0 evaluates each event on its own, and it ships no correlation or frequency rules. Each failed login is a ``low``-severity finding, so the monitor does the counting that Wazuh 4.x correlation rules did.

Endpoints
---------

This use case needs one monitored Ubuntu endpoint, one monitored Windows Server endpoint, and the RHEL endpoint without a Wazuh agent.

+---------------------+-------------------------------------------+
| Endpoint            | Role                                      |
+=====================+===========================================+
| RHEL 9.0            | Attacker. You run Hydra on this endpoint. |
+---------------------+-------------------------------------------+
| Ubuntu 24.04        | Victim of the SSH brute-force attack.     |
+---------------------+-------------------------------------------+
| Windows Server 2022 | Victim of the RDP brute-force attack.     |
+---------------------+-------------------------------------------+

.. _poc_brute_force_attack_configuration:

Configuration
-------------

Prepare the attacker and the two victims, then create the monitor that counts the failed logins.

.. _poc_brute_force_attack_rhel_endpoint:

RHEL endpoint
^^^^^^^^^^^^^

Hydra isn't in the Extra Packages for Enterprise Linux (EPEL) 9 repository, so you build it from source. The SSH module needs ``libssh``, and the RDP module needs FreeRDP.

#. Enable the CodeReady Linux Builder repository, which provides the development packages:

   .. code-block:: console

      $ sudo subscription-manager repos --enable codeready-builder-for-rhel-9-$(arch)-rpms

   On a RHEL instance on AWS, ``subscription-manager`` doesn't manage the repositories. Run ``sudo dnf config-manager --set-enabled codeready-builder-for-rhel-9-rhui-rpms`` instead.

#. Install the build tools and libraries:

   .. code-block:: console

      $ sudo dnf install -y gcc make git openssl-devel libssh-devel freerdp-devel

#. Download, build, and install Hydra:

   .. code-block:: console

      $ git clone https://github.com/vanhauser-thc/thc-hydra.git
      $ cd thc-hydra
      $ ./configure
      $ make
      $ sudo make install

#. Check that Hydra supports SSH and RDP:

   .. code-block:: console

      $ hydra -h | grep "Supported services"

   The list of services includes ``rdp`` and ``ssh``. If ``rdp`` is missing, the FreeRDP development package wasn't found when you ran ``./configure``.

#. Create a list of 10 wrong passwords for the attack:

   .. code-block:: console

      $ printf "wrong%s\n" 1 2 3 4 5 6 7 8 9 10 > ~/poc-passwords.txt

.. _poc_brute_force_attack_ubuntu_endpoint:

Ubuntu endpoint
^^^^^^^^^^^^^^^

The SSH server must accept password authentication, so that each Hydra attempt is a failed login. Ubuntu cloud images turn password authentication off.

#. Check whether the SSH server accepts passwords:

   .. code-block:: console

      $ sudo sshd -T | grep -i passwordauthentication

#. If the output is ``passwordauthentication no``, turn password authentication on and reload the SSH service:

   .. code-block:: console

      $ echo "PasswordAuthentication yes" | sudo tee /etc/ssh/sshd_config.d/01-poc-password-auth.conf
      $ sudo systemctl reload ssh

The file name must sort before the other files in ``/etc/ssh/sshd_config.d/``, because the SSH server uses the first value it reads.

You don't change the Wazuh agent configuration. The Wazuh agent reads the SSH authentication messages from the systemd journal by default.

.. _poc_brute_force_attack_windows_server_endpoint:

Windows Server endpoint
^^^^^^^^^^^^^^^^^^^^^^^

RDP must be on, and Windows must audit failed login attempts. Run these steps in PowerShell with administrator privileges.

#. Turn on RDP and allow it through Windows Defender Firewall:

   .. code-block:: ps1con

      > Set-ItemProperty -Path 'HKLM:\System\CurrentControlSet\Control\Terminal Server' -Name fDenyTSConnections -Value 0
      > Enable-NetFirewallRule -DisplayGroup "Remote Desktop"

#. Check that Windows audits failed login attempts:

   .. code-block:: ps1con

      > auditpol /get /subcategory:"Logon"

The **Logon** subcategory shows ``Success and Failure``. If it shows ``Success`` only, turn on failure auditing:

.. code-block:: ps1con

   > auditpol /set /subcategory:"Logon" /failure:enable

The Wazuh agent reads the Security event channel by default, so you don't change its configuration.

Wazuh dashboard
^^^^^^^^^^^^^^^

The monitor runs every minute. It groups the authentication failure findings of the last 5 minutes by agent and source IP address. Each group with 8 or more findings raises a monitor alert.

#. Go to **Explore** > **Alerting**, select the **Monitors** tab, and click **Create monitor**.

#. Fill in the following fields.

   +-------------------------+--------------------------------------+
   | Field                   | Value                                |
   +=========================+======================================+
   | Monitor name            | ``Repeated authentication failures`` |
   +-------------------------+--------------------------------------+
   | Monitor type            | Per bucket monitor                   |
   +-------------------------+--------------------------------------+
   | Monitor defining method | Extraction query editor              |
   +-------------------------+--------------------------------------+
   | Frequency               | By interval                          |
   +-------------------------+--------------------------------------+
   | Run every               | 1 Minute(s)                          |
   +-------------------------+--------------------------------------+
   | Indexes                 | ``wazuh-findings-v5-*``              |
   +-------------------------+--------------------------------------+

   Type the index pattern in **Indexes** and press **Enter**.

#. In the **Query** section, replace the content of **Define extraction query** with the following query. Paste it rather than typing it, because the editor closes brackets automatically.

   .. code-block:: json

      {
        "size": 0,
        "query": {
          "bool": {
            "filter": [
              {
                "term": {
                  "event.action": "authentication-failure"
                }
              },
              {
                "range": {
                  "@timestamp": {
                    "gte": "{{period_end}}||-5m",
                    "lte": "{{period_end}}",
                    "format": "epoch_millis"
                  }
                }
              }
            ]
          }
        },
        "aggregations": {
          "by_source": {
            "composite": {
              "sources": [
                {
                  "agent": {
                    "terms": {
                      "field": "wazuh.agent.name"
                    }
                  }
                },
                {
                  "source_ip": {
                    "terms": {
                      "field": "source.ip"
                    }
                  }
                }
              ]
            }
          }
        }
      }

   Where:

   -  ``event.action``: The finding field to count. SSH failures from the ``system-auth`` integration and RDP failures from the ``windows`` integration both set it to ``authentication-failure``.
   -  ``@timestamp`` range: The 5-minute window. Detectors write findings every one or two minutes, stamped with the time of the event, so a shorter window misses findings that arrive late.
   -  ``sources``: The fields that define a group, here the agent name and the source IP address. The visual editor can't group by ``source.ip``, which is why you use the extraction query editor.

      .. thumbnail:: /images/poc/brute-force-monitor-details.png
         :title: Monitor details
         :alt: Create monitor page with the monitor name, the per bucket monitor type, the extraction query editor, and the schedule filled in
         :align: center
         :width: 80%

#. In the **Triggers** section, click **Add trigger** and fill in the following fields.

   +----------------+------------------------------------------------------+
   | Field          | Value                                                |
   +================+======================================================+
   | Trigger name   | ``8 or more failures from one address in 5 minutes`` |
   +----------------+------------------------------------------------------+
   | Severity level | 2 (High)                                             |
   +----------------+------------------------------------------------------+

#. Replace the content of **Trigger condition** with the following condition:

   .. code-block:: json

      {
        "buckets_path": {
          "failures": "_count"
        },
        "parent_bucket_path": "by_source",
        "script": {
          "source": "params.failures >= 8",
          "lang": "painless"
        }
      }

   The threshold is ``params.failures >= 8``. It counts findings, not attempts. Each wrong SSH password generates one finding, and each SSH connection with an unknown user adds more, so the 10 attempts of the attack generate about 20 findings.

   .. thumbnail:: /images/poc/brute-force-monitor-trigger.png
      :title: Trigger of the monitor
      :alt: Trigger section of the monitor with the trigger name, the severity level, and the trigger condition
      :align: center
      :width: 80%

#. Click **Create**.

Attack emulation
----------------

Run these commands on the RHEL endpoint. Each one tries 10 passwords for a user that doesn't exist.

#. Run the SSH brute-force attack against the Ubuntu endpoint:

   .. code-block:: console

      $ hydra -l poc-attacker -P ~/poc-passwords.txt -t 4 ssh://<UBUNTU_IP>

   Replace ``<UBUNTU_IP>`` with the IP address of the Ubuntu endpoint. The output ends with ``1 of 1 target completed, 0 valid password found``.

#. Run the RDP brute-force attack against the Windows Server endpoint:

   .. code-block:: console

      $ hydra -l poc-attacker -P ~/poc-passwords.txt -t 1 rdp://<WINDOWS_SERVER_IP>

Replace ``<WINDOWS_SERVER_IP>`` with the IP address of the Windows Server endpoint. The output ends with ``1 of 1 target completed, 0 valid password found``. The command uses ``-t 1``, because RDP doesn't accept multiple parallel connections well.

View the findings
-----------------

You see one or more ``low``-severity findings for each failed login a few minutes after the attack. Then the monitor raises one alert for each victim endpoint.

+----------------+----------------------------------------------------------------------------------------+---------------------------------------------------+
| Endpoint       | Finding title                                                                          | Findings per attempt                              |
+================+========================================================================================+===================================================+
| Ubuntu         | ``Failed authentication attempt - poc-attacker`` and ``Failed authentication attempt`` | One or more, one for each log line of the attempt |
+----------------+----------------------------------------------------------------------------------------+---------------------------------------------------+
| Windows Server | ``Logon failed - poc-attacker``                                                        | One                                               |
+----------------+----------------------------------------------------------------------------------------+---------------------------------------------------+

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``event.action: authentication-failure`` in the search bar and click **Update**.

   .. thumbnail:: /images/poc/brute-force-findings.png
      :title: Authentication failure findings
      :alt: Findings tab listing the authentication failure findings for the Ubuntu and Windows Server endpoints
      :align: center
      :width: 80%

#. Expand a finding and check ``source.ip``, which holds the IP address of the RHEL endpoint, and ``user.name``, which holds ``poc-attacker``.

   .. thumbnail:: /images/poc/brute-force-finding-details.png
      :title: Details of an authentication failure finding
      :alt: Document details of an authentication failure finding with the source.ip and user.name fields highlighted
      :align: center
      :width: 80%

#. Go to **Explore** > **Alerting** and select the **Alerts** tab.

You see one row of the **Repeated authentication failures** monitor. It shows 2 alerts, one for each victim endpoint.

.. thumbnail:: /images/poc/brute-force-alerts.png
   :title: Alerts of the monitor
   :alt: Alerts tab with one row of the Repeated authentication failures monitor showing 2 alerts
   :align: center
   :width: 80%

Click **2 alerts** to see the alerts. The alerts don't show the agent name or the source address. To see them, check the findings from step 3.

.. thumbnail:: /images/poc/brute-force-alert-details.png
   :title: Alert details of the monitor
   :alt: Alerts by 8 or more failures from one address in 5 minutes, with the two active alerts of the Repeated authentication failures monitor
   :align: center
   :width: 80%

The SSH attack also generates ``SSH connection closed before authentication - <RHEL_IP>`` findings, with ``event.action: connection-closed``. The monitor doesn't count them.

Troubleshooting
---------------

Run these checks when the expected findings or monitor alerts don't appear.

+-------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                             | How to check it                                                                                                                                                                                                                                   | If it fails                                                                                                                                                                                                                                                                    |
+===========================================+===================================================================================================================================================================================================================================================+================================================================================================================================================================================================================================================================================+
| Hydra supports SSH and RDP                | On the RHEL endpoint, run ``hydra -h | grep "Supported services"``. The list of services includes ``rdp`` and ``ssh``.                                                                                                                            | If ``rdp`` is missing, the FreeRDP development package wasn't found when you ran ``./configure``. Enable the repository as in step 1 of :ref:`RHEL endpoint <poc_brute_force_attack_rhel_endpoint>`, install the packages from step 2, and build Hydra again.                  |
+-------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The SSH server accepts passwords          | On the Ubuntu endpoint, run ``sudo sshd -T | grep -i passwordauthentication``. The output is ``passwordauthentication yes``.                                                                                                                      | Without it, Hydra prints ``does not support password authentication`` and stops, and the Ubuntu endpoint logs no failed passwords. Run the two commands of step 2 of :ref:`Ubuntu endpoint <poc_brute_force_attack_ubuntu_endpoint>` and run the attack again.                 |
+-------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Hydra reaches the Windows Server endpoint | On the RHEL endpoint, run ``hydra -l poc-attacker -P ~/poc-passwords.txt -t 1 rdp://<WINDOWS_SERVER_IP>``. The output ends with ``1 of 1 target completed, 0 valid password found``.                                                              | If Hydra prints ``[ERROR] could not connect to rdp://<IP>:3389``, the IP address is wrong or port 3389 is closed. Check the IP address and run the commands of step 1 of :ref:`Windows Server endpoint <poc_brute_force_attack_windows_server_endpoint>`.                      |
+-------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Windows audits failed login attempts      | On the Windows Server endpoint, open **Event Viewer** > **Windows Logs** > **Security**. Event ID 4625 is listed for ``poc-attacker``.                                                                                                            | Run ``auditpol /get /subcategory:"Logon"``. If it shows ``Success`` only, run ``auditpol /set /subcategory:"Logon" /failure:enable`` and run the attack again.                                                                                                                 |
+-------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The integrations are enabled              | In the Wazuh dashboard, go to **Ruleset management** > **Overview** and select the **Standard** space. ``system-auth`` and ``windows`` show as enabled.                                                                                           | Enable the missing integration and run the attack again. While it's off, Wazuh drops the events without any message.                                                                                                                                                           |
+-------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The monitor runs                          | In the Wazuh dashboard, go to **Explore** > **Alerting** > **Monitors**. **Repeated authentication failures** shows as enabled.                                                                                                                   | If it's disabled, select it, click **Actions**, and select **Enable**. If it's missing, create it as in the Wazuh dashboard part of :ref:`Configuration <poc_brute_force_attack_configuration>`, and paste the extraction query and trigger condition rather than typing them. |
+-------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The threshold is reached                  | In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting**, click the **Findings** tab, and search for ``event.action: authentication-failure``. At least 8 findings from one endpoint and ``source.ip`` appear within 5 minutes. | On the RHEL endpoint, run the attack again. The monitor counts only findings of the last 5 minutes.                                                                                                                                                                            |
+-------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or complete these steps.

#. Wait at least 5 minutes after the attack, and then go to **Explore** > **Alerting** > **Monitors**, select the **Repeated authentication failures** monitor, and select **Actions** > **Delete**.

   The wait lets the monitor alerts complete. Monitor alerts that are still active when you delete the monitor stay in the **Alerts** list.

#. On the Ubuntu endpoint, remove the SSH password authentication file if you created it, and reload the SSH service:

   .. code-block:: console

      $ sudo rm -f /etc/ssh/sshd_config.d/01-poc-password-auth.conf
      $ sudo systemctl reload ssh

#. On the RHEL endpoint, delete the password list:

   .. code-block:: console

      $ rm -f ~/poc-passwords.txt

#. On the Windows Server endpoint, turn off RDP and failure auditing if you turned them on for this use case. Run these commands in PowerShell with administrator privileges:

   .. code-block:: ps1con

      > Set-ItemProperty -Path 'HKLM:\System\CurrentControlSet\Control\Terminal Server' -Name fDenyTSConnections -Value 1
      > Disable-NetFirewallRule -DisplayGroup "Remote Desktop"
      > auditpol /set /subcategory:"Logon" /failure:disable
