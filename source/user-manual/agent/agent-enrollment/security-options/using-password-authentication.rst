.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Password authentication requires a shared password during enrollment. Learn more in this section of the documentation.

Enroll Wazuh agents with password authentication
================================================

Password authentication requires a shared password during enrollment. The Wazuh manager accepts the enrollment request only when the Wazuh agent provides the configured password.

A Wazuh agent sends the enrollment password when it finds it in the file that ``<enrollment><authorization_pass_path>`` names.

Follow the steps below to configure password authentication on different operating systems:

.. contents::
   :local:
   :depth: 3
   :backlinks: none

Prerequisites
-------------

Before a Wazuh agent can be enrolled in the Wazuh manager using the password authentication method, you must complete the following on the Wazuh manager:

#. Check that the ``<auth>`` section of the Wazuh manager configuration file ``/etc/wazuh-manager/wazuh-manager.conf`` includes the following setting. The installer adds it. If ``<use_password>`` is absent, the default value is ``yes``:

   .. code-block:: xml

      <auth>
        <use_password>yes</use_password>
      </auth>

#. Set a password to be used for Wazuh agent enrollment. You can achieve this in two ways:

   -  **Recommended** - Set your password. This is done by creating the ``/etc/wazuh-manager/authd.pass`` file on the Wazuh manager with your password.

      #. Replace ``<CUSTOM_PASSWORD>`` with your chosen Wazuh agent enrollment password and run the following command. The password must be 16 to 4095 bytes long, or the Wazuh manager doesn't start:

         .. code-block:: console

            # echo "<CUSTOM_PASSWORD>" > /etc/wazuh-manager/authd.pass

      #. Change the ``authd.pass`` file permissions and ownership.

         .. code-block:: console

            # chmod 640 /etc/wazuh-manager/authd.pass
            # chown root:wazuh-manager /etc/wazuh-manager/authd.pass

      #. Restart the Wazuh service for the changes to take effect.

         .. code-block:: console

            # systemctl restart wazuh-manager

   -  Alternatively, use the random enrollment password that the Wazuh manager generates at its first start.

      #. Run the following command to confirm that the Wazuh manager generated the password:

         .. code-block:: console

            # grep authd.pass /var/wazuh-manager/logs/wazuh-manager.log

         .. code-block:: none
            :class: output

            2026/07/09 16:15:06 wazuh-manager-authd: INFO: A new enrollment password was generated and written to '/etc/wazuh-manager/authd.pass'

      #. Run the following command to view the generated password:

         .. code-block:: console

            # cat /etc/wazuh-manager/authd.pass

         .. code-block:: none
            :class: output

            3f1c9a7e52d84b60a9e1f2c7d4b8e05a6c3d9f1b7e2a4c8d0f5b6a9e3c7d1f20

   .. note::

      In a Wazuh manager cluster, the enrollment password belongs to the Wazuh master node and is distributed to the Wazuh worker nodes automatically. A Wazuh worker node rejects enrollment requests until it receives the password.

Linux/Unix
----------

Follow these steps to enroll a Linux/Unix endpoint with password authentication:

#. Launch the terminal with root permissions, and create the ``/var/ossec/etc/authd.pass`` file with the Wazuh agent enrollment password in it. Replace ``<CUSTOM_PASSWORD>`` with the Wazuh agent enrollment password from the Wazuh manager.

   .. code-block:: console

      # echo "<CUSTOM_PASSWORD>" > /var/ossec/etc/authd.pass

   Set the ``authd.pass`` file permissions to 640, with root as the owner and wazuh as the group:

   .. code-block:: console

      # chmod 640 /var/ossec/etc/authd.pass
      # chown root:wazuh /var/ossec/etc/authd.pass
      # ls -l /var/ossec/etc/authd.pass

   The output below shows the recommended file owner and permissions.

   .. code-block:: none
      :class: output

      -rw-r-----. 1 root wazuh   33 Jul 10 16:39 authd.pass

#. (Optional) If your password file isn't in the default location (``/var/ossec/etc/authd.pass``), include the ``authorization_pass_path`` setting in the Wazuh agent configuration. Replace ``<PATH_TO_PASSWORD_FILE>`` with the filepath of the password file.

   .. code-block:: xml
      :emphasize-lines: 4

      <ossec_config>
        <agent>
          <enrollment>
            <authorization_pass_path><PATH_TO_PASSWORD_FILE></authorization_pass_path>
          </enrollment>
        </agent>
      </ossec_config>

#. Add the Wazuh manager IP address or fully qualified domain name (FQDN) in the Wazuh agent configuration file ``/var/ossec/etc/ossec.conf``.

   .. code-block:: xml
      :emphasize-lines: 4

      <ossec_config>
        <agent>
          <manager>
            <endpoint><WAZUH_MANAGER_ADDRESS></endpoint>
          </manager>
        </agent>
      </ossec_config>

#. Restart the Wazuh agent to make the changes effective:

   .. code-block:: console

      # systemctl restart wazuh-agent

#. In the Wazuh dashboard, click the upper-left menu icon and go to **Agents management** > **Summary**. The Wazuh agent shows the Active status.

   .. thumbnail:: /images/manual/agent/linux-password-check-newly-enrolled.png
      :title: Check newly enrolled Wazuh agent - Linux
      :alt: Check newly enrolled Wazuh agent - Linux
      :align: center
      :width: 80%

Windows
-------

Follow these steps to enroll a Windows endpoint with password authentication:

On 32-bit Windows, the Wazuh agent is in ``C:\Program Files\ossec-agent`` instead of ``C:\Program Files (x86)\ossec-agent``.

#. Launch PowerShell as an administrator.

#. Create a file called ``authd.pass`` and save the password. Replace ``<CUSTOM_PASSWORD>`` with the Wazuh agent enrollment password created on the Wazuh manager.

   For 32-bit systems

   .. code-block:: pwsh-session

      > Set-Content -Path "C:\Program Files\ossec-agent\authd.pass" -Value "<CUSTOM_PASSWORD>" -Encoding ascii

   For 64-bit systems

   .. code-block:: pwsh-session

      > Set-Content -Path "C:\Program Files (x86)\ossec-agent\authd.pass" -Value "<CUSTOM_PASSWORD>" -Encoding ascii

#. (Optional) If your password file isn't in the default location (``C:\Program Files (x86)\ossec-agent\authd.pass``), include the ``authorization_pass_path`` setting in the Wazuh agent configuration. Replace ``<PATH_TO_PASSWORD_FILE>`` with the filepath of the password file.

   .. code-block:: xml
      :emphasize-lines: 4

      <ossec_config>
        <agent>
          <enrollment>
            <authorization_pass_path><PATH_TO_PASSWORD_FILE></authorization_pass_path>
          </enrollment>
        </agent>
      </ossec_config>

#. Add the Wazuh manager IP address or fully qualified domain name (FQDN) in the Wazuh agent configuration file ``C:\Program Files (x86)\ossec-agent\ossec.conf``.

   .. code-block:: xml
      :emphasize-lines: 4

      <ossec_config>
        <agent>
          <manager>
            <endpoint><WAZUH_MANAGER_ADDRESS></endpoint>
          </manager>
        </agent>
      </ossec_config>

#. Restart the Wazuh agent to make the changes effective.

   .. tabs::

      .. group-tab:: PowerShell (as an administrator):

         .. code-block:: pwsh-session

            > Restart-Service -Name WazuhSvc

      .. group-tab:: CMD (as an administrator):

         .. code-block:: doscon

            > net stop WazuhSvc
            > net start WazuhSvc

#. In the Wazuh dashboard, click the upper-left menu icon and go to **Agents management** > **Summary**. The Wazuh agent shows the Active status.

   .. thumbnail:: /images/manual/agent/windows-password-check-newly-enrolled.png
      :title: Check newly enrolled Wazuh agent - Windows
      :alt: Check newly enrolled Wazuh agent - Windows
      :align: center
      :width: 80%

macOS
-----

Follow the steps below to enroll a macOS endpoint with password authentication:

#. Launch the terminal with root permissions, create a file called ``/Library/Ossec/etc/authd.pass``, and save the password to it. Replace ``<CUSTOM_PASSWORD>`` with the Wazuh agent enrollment password created on the Wazuh manager:

   .. code-block:: console

      # echo "<CUSTOM_PASSWORD>" > /Library/Ossec/etc/authd.pass

   Set the ``authd.pass`` file permissions to 640, with root as the owner and wazuh as the group:

   .. code-block:: console

      # chmod 640 /Library/Ossec/etc/authd.pass
      # chown root:wazuh /Library/Ossec/etc/authd.pass

   The output below shows the recommended file owner and permissions:

   .. code-block:: none
      :class: output

      -rw-r-----  1 root  wazuh  33 Jul 09 20:26 /Library/Ossec/etc/authd.pass

#. (Optional) If your password file isn't in the default location (``/Library/Ossec/etc/authd.pass``), include the ``authorization_pass_path`` setting in the Wazuh agent configuration. Replace ``<PATH_TO_PASSWORD_FILE>`` with the filepath of the password file.

   .. code-block:: xml
      :emphasize-lines: 4

      <ossec_config>
        <agent>
          <enrollment>
            <authorization_pass_path><PATH_TO_PASSWORD_FILE></authorization_pass_path>
          </enrollment>
        </agent>
      </ossec_config>

#. Add the Wazuh manager IP address or fully qualified domain name (FQDN) in the Wazuh agent configuration file ``/Library/Ossec/etc/ossec.conf``.

   .. code-block:: xml
      :emphasize-lines: 4

      <ossec_config>
        <agent>
          <manager>
            <endpoint><WAZUH_MANAGER_ADDRESS></endpoint>
          </manager>
        </agent>
      </ossec_config>

#. Restart the Wazuh agent to make the changes effective:

   .. code-block:: console

      # /Library/Ossec/bin/wazuh-control restart

#. In the Wazuh dashboard, click the upper-left menu icon and go to **Agents management** > **Summary**. The Wazuh agent shows the Active status.

   .. thumbnail:: /images/manual/agent/macOS-check-newly-enrolled.png
      :title: Check newly enrolled Wazuh agent - macOS
      :alt: Check newly enrolled Wazuh agent - macOS
      :align: center
      :width: 80%
