.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn more about how to successfully install the Wazuh agent on Windows systems in this section of our Installation Guide.

Deploying Wazuh agents on Windows endpoints
===========================================

Before you start, make sure you have:

-  An enrollment token. Create it on the Wazuh manager, as described in :ref:`Generate the enrollment token <generate_enrollment_token>`, or in the Wazuh dashboard, under **Agents management** > **Enrollment tokens**.
-  An endpoint that reaches the Wazuh manager on port 1517/TCP and runs a supported Windows version. See :doc:`Requirements </user-manual/agent/agent-enrollment/requirements>`.
-  Administrator privileges on the endpoint.

#. Download the `Windows installer <https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR_WINDOWS|/windows/wazuh-agent-|WAZUH_CURRENT_WINDOWS|-|WAZUH_REVISION_WINDOWS|.msi>`__ to start the installation process.

#. Select the installation method you want to follow: Command Line Interface (CLI) or Graphical User Interface (GUI).

   .. tabs::

      .. group-tab:: CLI

         #. Choose one of the command shell alternatives to deploy the Wazuh agent on your endpoint. Make sure the downloaded Wazuh agent installation file is in your working directory and run the following command.

            -  Using CMD:

               .. code-block:: doscon

                  > start /wait wazuh-agent-|WAZUH_CURRENT_WINDOWS|-|WAZUH_REVISION_WINDOWS|.msi /q WAZUH_ENROLLMENT_TOKEN="<ENROLLMENT_TOKEN>" WAZUH_AGENT_NAME="<AGENT_NAME>"

            -  Using PowerShell:

               .. code-block:: ps1con

                  > Start-Process -FilePath ".\wazuh-agent-|WAZUH_CURRENT_WINDOWS|-|WAZUH_REVISION_WINDOWS|.msi" -ArgumentList '/q WAZUH_ENROLLMENT_TOKEN="<ENROLLMENT_TOKEN>" WAZUH_AGENT_NAME="<AGENT_NAME>"' -Wait

            Replace ``<ENROLLMENT_TOKEN>`` with the token you created in :ref:`Generate the enrollment token <generate_enrollment_token>`. Replace ``<AGENT_NAME>`` with a name that no other agent uses, for example, the endpoint's host name. If you omit ``WAZUH_AGENT_NAME``, the agent enrolls under the endpoint's host name.

            For additional deployment options such as agent group, see the :doc:`Deployment variables </user-manual/agent/agent-enrollment/deployment-variables/index>` section.

            .. note::

               To keep the token out of the shell history, install without the deployment variables, then enroll the agent from a token file, as :ref:`Troubleshooting Wazuh agent installation and startup <troubleshooting_agent_installation_windows>` describes.

         #. The Wazuh agent service name is ``WazuhSvc``, and its display name is Wazuh. Start the Wazuh agent from the GUI or by running:

            -  Using CMD:

               .. code-block:: doscon

                  > NET START WazuhSvc

            -  Using PowerShell:

               .. code-block:: ps1con

                  > Start-Service WazuhSvc

         #. Check that the Wazuh agent is enrolled and connected. In PowerShell, run:

            .. code-block:: ps1con

               > Get-Service WazuhSvc
               > Select-String -Path "C:\Program Files (x86)\ossec-agent\ossec.log" -Pattern "enrollment succeeded|ERR_|rejected|malformed|bootstrap failed"

            ``Get-Service`` shows ``Running``, and ``Select-String`` shows ``Token bootstrap: enrollment succeeded``. If ``Get-Service`` shows ``StopPending`` or ``Stopped`` within a few seconds of the start, wait a few seconds and run it again.

            If the service stopped or the agent didn't enroll, see :ref:`Troubleshooting Wazuh agent installation and startup <troubleshooting_agent_installation_windows>` at the end of this section.

         In the Wazuh dashboard, **Agents management** > **Summary** lists the agent as **Active**. Its first findings can take a few minutes to appear on a new deployment. The installation process is now complete, and the Wazuh agent is successfully installed and configured.

      .. group-tab:: GUI

         #. Run the Windows installer. Accept the license agreement and click **Install**. On the last screen, select **Run Agent configuration interface** and click **Finish**. To open the agent GUI later, open the Start menu and select **Wazuh Agent Manager** in the **Wazuh** folder. The agent GUI lets you configure the agent, open the log file, and start or stop the service.

         #. In the agent GUI, go to **Manage** > **Enroll**, paste the enrollment token, and click **OK**. The GUI shows **Agent enrolled.** Click **OK**. When asked **Start the Wazuh agent service now?**, click **Yes**. The GUI enrolls the agent under the computer's host name. To choose another name, use the CLI method and set ``WAZUH_AGENT_NAME``.

            .. thumbnail:: /images/installation/windows-agent-gui-manage-enroll.png
               :align: center
               :width: 80%
               :title: Manage Enroll in the Windows agent GUI
               :alt: Manage Enroll in the Windows agent GUI

         In the Wazuh dashboard, **Agents management** > **Summary** lists the agent as **Active**. Its first findings can take a few minutes to appear on a new deployment. The installation process is now complete, and the Wazuh agent is successfully installed on your Windows endpoint.

By default, all agent files are stored in ``C:\Program Files (x86)\ossec-agent`` after the installation.

.. _troubleshooting_agent_installation_windows:

Troubleshooting Wazuh agent installation and startup
----------------------------------------------------

If the service stopped or the agent didn't enroll, the cause is one of these:

-  ``ERR_BAD_TOKEN``: the installer refused the token, for example because it lost a character when you copied it. No token was stored, and the service stops when you start it.
-  ``Enrollment rejected by the manager`` or ``Enrollment-token bootstrap failed`` means that the Wazuh manager refused the enrollment. For example, the token was revoked or expired, or another agent already uses the name. With a revoked or expired token the service stops. With a name that another agent uses, the service keeps running and retries.

If the manager refused the name (``Duplicate name``), remove the other agent from the Wazuh manager, or edit ``<agent_name>`` inside ``<enrollment>`` in ``C:\Program Files (x86)\ossec-agent\ossec.conf``, or uninstall and reinstall with another ``WAZUH_AGENT_NAME``.

In each case, enroll the agent with a valid token. Replace ``<TOKEN_FILE_PATH>`` with a file path, for example ``C:\wazuh-token.txt``. In an administrator PowerShell, run:

.. code-block:: ps1con
   :emphasize-lines: 2,3,4

   > Stop-Service WazuhSvc
   > Set-Content -Path "<TOKEN_FILE_PATH>" -Value '<ENROLLMENT_TOKEN>' -Encoding ascii
   > & "C:\Program Files (x86)\ossec-agent\wazuh-agent-auth.exe" --token-file "<TOKEN_FILE_PATH>"
   > Remove-Item "<TOKEN_FILE_PATH>"
   > Start-Service WazuhSvc

You can also uninstall the agent and reinstall it with a valid token. After ``ERR_BAD_TOKEN``, the agent enrolls under the endpoint's host name. ``Select-String`` keeps showing the old failure lines above the new success line, because ``C:\Program Files (x86)\ossec-agent\ossec.log`` keeps them.
