.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to install the Wazuh agent on Linux, Windows, and macOS, how to create an enrollment token, and how to re-enroll an agent.

Wazuh agent
===========

Install the Wazuh agent on each endpoint you want to monitor. It sends the endpoint's data to the Wazuh manager over an encrypted, authenticated connection on port 1517/TCP.

For the supported versions, see :doc:`Requirements </user-manual/agent/agent-enrollment/requirements>`.

You can install a Wazuh agent in two ways:

-  From the Wazuh dashboard: Use **Deploy new agent**, as described in :ref:`Installing from the Wazuh dashboard <agent_installing_from_dashboard>`. The wizard generates the enrollment token for you. Use this method for a few endpoints.
-  From the command line: Create an enrollment token on the Wazuh manager, then install the Wazuh agent for your operating system, as described in :ref:`Installing from the command line <agent-installation-requirements>`. Use this method to script the installation or to deploy to many endpoints.

.. note:: The Wazuh agent is compatible with a Wazuh manager of the same version or later.

.. _agent_installing_from_dashboard:

Installing from the Wazuh dashboard
-----------------------------------

#. Go to **Agents management** > **Summary** and click **Deploy new agent**.

   .. thumbnail:: /images/installation/deploy-new-agent-from-ui.png
      :align: center
      :width: 80%
      :title: Deploy new agent button
      :alt: Deploy new agent button

#. Select the package for your endpoint. Under **Server address**, select an address that the Wazuh agents can reach. The list shows the addresses in the agent listener certificate of the Wazuh manager.

#. Click **Generate token**. Optionally, set the agent name and groups. The token from the Deploy new agent wizard is valid for 1 day by default.

#. Run the commands that the wizard shows on the endpoint. When the Wazuh agent starts, **Agents management** > **Summary** lists it as **Active**.

.. raw:: html

   <details>
   <summary><b>The address isn't in the list, or the dashboard refuses it</b></summary>

The address must be in the agent listener certificate of the Wazuh manager, as :ref:`Generate the enrollment token <generate_enrollment_token>` describes. For any other address, the Wazuh dashboard shows ``API error: ERR_BAD_REQUEST - Enrollment token refused: address not in certificate SAN``. To fix it, see :ref:`Enrollment token refused: address not in certificate SAN <enrollment_token_refused_address_not_in_certificate_san>`.

.. raw:: html

   </details>

.. thumbnail:: /images/installation/deploy-new-agent-from-ui-options.png
   :align: center
   :width: 80%
   :title: Deploy a new agent instructions
   :alt: Deploy a new agent instructions

.. _agent-installation-requirements:

Installing from the command line
--------------------------------

To install a Wazuh agent from the command line, first generate an enrollment token on the Wazuh manager. Then install the Wazuh agent on the endpoint. In a cluster, create the token on the master node.

.. _generate_enrollment_token:

Generate the enrollment token
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Complete the following steps on the Wazuh manager master node to generate the enrollment token.

#. List the addresses that agents can use to reach the Wazuh manager:

   .. code-block:: console

      # openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName

   The output looks similar to this:

   .. code-block:: none
      :class: output

      IP Address:192.168.33.142, DNS:wazuh.example.com, DNS:localhost, IP Address:127.0.0.1, IP Address:0:0:0:0:0:0:0:1

   Use an address from this list. A token for any other address fails with ``ERROR 9025: Enrollment token refused: address not in certificate SAN``. In a cluster, this is the agent listener certificate of the master node. To create tokens for a worker node's address, add it to that certificate first.

   If an address that agents use isn't in the list, add it to the agent listener certificate, ``remoted.pem``, first, as :ref:`Agent connection address <wazuh_manager_agent_connection_address>` describes. Examples are a load balancer, a NAT address, or a public name.

#. Run the following command to create an enrollment token. Replace ``<WAZUH_MANAGER_ADDRESS>`` with an address from that list that the endpoints can resolve and reach. Use the Wazuh manager's IP address or a DNS name that resolves to it. Don't use ``localhost``, ``127.0.0.1``, or ``::1``. Use a DNS name if agents must verify the Wazuh manager by name or its IP address can change.

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <WAZUH_MANAGER_ADDRESS>

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      eyJ2ZXIiO***********TM3IiwicGluIjoiWThMTGU5SHVpM3RMZ0xL****************WZyIs0tem5ERVI0Qm9NSVR********dNRXcifQ
      id: 6WKOJawvF--znDE***IQ
      endpoint: 192.168.33.137
      expires: 2026-11-01T02:49:26Z (1793501366)
      pin: 63c2cb7bd1******6cd8ea****02158
      credential: yes
      WARNING: the token address '192.168.33.137' is an IP address: the token stops working if the manager's address changes. Use a DNS name if the manager's IP address can change.

   The token is the long line starting with ``eyJ``. The command displays the token only once. By default, tokens created with this command, through the Wazuh manager API, or on the Enrollment tokens page are valid for 30 days and can enroll any number of agents. Treat the token like a password.

   To limit a token's lifetime or number of uses, or to list and revoke tokens, see :doc:`Enrollment tokens </user-manual/reference/tools/enrollment-tokens>`.

   To save the token to a file that only root can read, run the command this way instead. Only the token goes to the file.

   .. code-block:: console

      # (umask 077 && /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <WAZUH_MANAGER_ADDRESS> > <TOKEN_FILE_PATH>)

   You can also create, list, and revoke tokens in the Wazuh dashboard, under **Agents management** > **Enrollment tokens**. Click **Create token**. The **Address** list shows the names in the Wazuh manager agent listener certificate. Select one that endpoints can resolve and reach, and click **Create**. The dashboard shows the token only once.

   .. thumbnail:: /images/installation/enrollment-tokens-list.png
      :title: Enrollment tokens list
      :alt: Enrollment tokens list
      :align: center
      :width: 80%

   .. thumbnail:: /images/installation/create-enrollment-token.png
      :title: Create enrollment token
      :alt: Create enrollment token
      :align: center
      :width: 80%

#. Copy the token. You pass it as ``WAZUH_ENROLLMENT_TOKEN`` when you install the Wazuh agent, as the section for your operating system describes. The installation doesn't start the Wazuh agent. The agent enrolls with the Wazuh manager when it first starts.

.. note::

   To enroll a Wazuh agent that already has a key, for example, after you move it to another Wazuh manager, see :ref:`Re-enrolling a Wazuh agent <reenrolling_wazuh_agent>`.

Install the Wazuh agent
^^^^^^^^^^^^^^^^^^^^^^^

Select your operating system and follow the instructions.

.. raw:: html

   <div class="link-boxes-group layout-6">
   <div class="link-boxes-item">
   <a class="link-boxes-link" href="./wazuh-agent-package-linux.html">
   <p class="link-boxes-label">Linux</p>

.. image:: /images/installation/linux.png
   :alt: Linux penguin mascot logo
   :align: center

.. raw:: html

   </a>
   </div>
   <div class="link-boxes-item">
   <a class="link-boxes-link" href="./wazuh-agent-package-windows.html">
   <p class="link-boxes-label">Windows</p>

.. image:: /images/installation/windows-logo.png
   :alt: Windows logo
   :align: center

.. raw:: html

   </a>
   </div>
   <div class="link-boxes-item">
   <a class="link-boxes-link" href="./wazuh-agent-package-macos.html">
   <p class="link-boxes-label">macOS</p>

.. image:: /images/installation/macOS-logo.png
   :alt: macOS Apple logo
   :align: center

.. raw:: html

   </a>
   </div>
   </div>

In a large environment with many servers or endpoints, automation tools such as SCCM or :doc:`Ansible </deployment-options/deploying-with-ansible/guide/index>` can make the deployment easier.

.. _reenrolling_wazuh_agent:

Re-enrolling a Wazuh agent
--------------------------

If a Wazuh agent already has a key, ``wazuh-agent-auth`` refuses a new token with "this agent already has a key". You see the refusal when you move the agent to another Wazuh manager or after you reinstall the central components. Deleting the agent on the Wazuh manager doesn't clear the key.

If the Wazuh manager still lists the agent, remove it there first, as :doc:`Remove agents </user-manual/agent/agent-management/remove-agents>` describes. Otherwise, the Wazuh manager refuses the enrollment with ``Duplicate name``.

To enroll the agent again, run these commands on the endpoint. Replace ``<ENROLLMENT_TOKEN>`` with a token from :ref:`Generate the enrollment token <generate_enrollment_token>`, and ``<TOKEN_FILE_PATH>`` with a file path, for example ``/root/wazuh-token`` or ``C:\wazuh-token.txt``. On Linux and macOS, the command that creates the file waits for the token. Paste it, press Enter, and then press Ctrl+D.

.. tabs::

   .. group-tab:: Linux

      .. code-block:: console
         :emphasize-lines: 2,3,4

         # systemctl stop wazuh-agent
         # (umask 077 && cat > <TOKEN_FILE_PATH>)
         # /var/ossec/bin/wazuh-agent-auth --force-enroll --token-file <TOKEN_FILE_PATH>
         # rm -f <TOKEN_FILE_PATH>
         # systemctl start wazuh-agent

   .. group-tab:: macOS

      .. code-block:: console
         :emphasize-lines: 2,3,4

         # launchctl bootout system /Library/LaunchDaemons/com.wazuh.agent.plist
         # (umask 077 && cat > <TOKEN_FILE_PATH>)
         # /Library/Ossec/bin/wazuh-agent-auth --force-enroll --token-file <TOKEN_FILE_PATH>
         # rm -f <TOKEN_FILE_PATH>
         # launchctl bootstrap system /Library/LaunchDaemons/com.wazuh.agent.plist

   .. group-tab:: Windows

      Run these commands in an administrator PowerShell:

      .. code-block:: ps1con
         :emphasize-lines: 2,3,4

         > Stop-Service WazuhSvc
         > Set-Content -Path "<TOKEN_FILE_PATH>" -Value '<ENROLLMENT_TOKEN>' -Encoding ascii
         > & "C:\Program Files (x86)\ossec-agent\wazuh-agent-auth.exe" --force-enroll --token-file "<TOKEN_FILE_PATH>"
         > Remove-Item "<TOKEN_FILE_PATH>"
         > Start-Service WazuhSvc

On Windows, you can also use **Manage** > **Enroll** in the agent GUI. It asks you to confirm that the agent gets a new ID.

The agent gets a new ID and trusts the CA of the new Wazuh manager. It enrolls with the name in ``<agent_name>`` inside ``<enrollment>``, or with the host name when that isn't set. A name set only on the Wazuh manager, for example with ``POST /agents``, isn't kept.

In the first minute after the start, the agent log can show ``credential rejected (401); re-enrolling.`` and ``Manager unreachable``. The agent can show as disconnected while the Wazuh manager loads the new key. The agent enrolls again by itself and connects. If it's still disconnected after a minute, check the agent log: ``/var/ossec/logs/ossec.log`` on Linux, ``/Library/Ossec/logs/ossec.log`` on macOS, or ``C:\Program Files (x86)\ossec-agent\ossec.log`` on Windows.

.. rst-class:: d-none

.. toctree::
    :hidden:
    :maxdepth: 2

    Linux <wazuh-agent-package-linux>
    Windows <wazuh-agent-package-windows>
    macOS <wazuh-agent-package-macos>
