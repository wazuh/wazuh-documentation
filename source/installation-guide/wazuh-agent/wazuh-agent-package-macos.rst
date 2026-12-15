.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn more about how to successfully install the Wazuh agent on macOS systems in this section of our Installation Guide.

Deploying Wazuh agents on macOS endpoints
=========================================

Before you start, make sure you have:

-  An enrollment token. Create it on the Wazuh manager, as described in :ref:`Generate the enrollment token <generate_enrollment_token>`, or in the Wazuh dashboard, under **Agents management** > **Enrollment tokens**.
-  A Mac that reaches the Wazuh manager on port 1517/TCP and runs a supported macOS version: Sonoma (14), Sequoia (15) or Tahoe (26), and also macOS 27 on Apple Silicon. See :doc:`Requirements </user-manual/agent/agent-enrollment/requirements>`.
-  Root user privileges to run the commands below.

.. |macOS_intel_64| replace:: `wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.intel64.pkg <|WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR_OSX|/macos/wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.intel64.pkg>`__
.. |macOS_arm64| replace:: `wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.arm64.pkg <|WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR_OSX|/macos/wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.arm64.pkg>`__

#. Check the Mac's processor with ``uname -m``. ``arm64`` means Apple Silicon, and ``x86_64`` means Intel.

#. Select the installation method you want to follow: command line interface (CLI) or graphical user interface (GUI).

   .. tabs::

      .. group-tab:: CLI

         #. Run the following command to download and deploy the Wazuh agent on your endpoint.

            Replace ``<ENROLLMENT_TOKEN>`` with the token you created in :ref:`Generate the enrollment token <generate_enrollment_token>`. Replace ``<AGENT_NAME>`` with a name that no other agent uses, for example, the endpoint's host name. If you omit ``WAZUH_AGENT_NAME``, the agent enrolls under the endpoint's host name.

            .. tabs::

               .. group-tab:: Intel

                  .. code-block:: console
                     :emphasize-lines: 2

                     # curl -O |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR_OSX|/macos/wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.intel64.pkg
                     # (umask 077 && echo "WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>'" > /tmp/wazuh_envs && echo "WAZUH_AGENT_NAME='<AGENT_NAME>'" >> /tmp/wazuh_envs) && installer -pkg wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.intel64.pkg -target /

                  The installer deletes ``/tmp/wazuh_envs`` when it finishes.

               .. group-tab:: Apple Silicon

                  .. code-block:: console
                     :emphasize-lines: 2

                     # curl -O |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR_OSX|/macos/wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.arm64.pkg
                     # (umask 077 && echo "WAZUH_ENROLLMENT_TOKEN='<ENROLLMENT_TOKEN>'" > /tmp/wazuh_envs && echo "WAZUH_AGENT_NAME='<AGENT_NAME>'" >> /tmp/wazuh_envs) && installer -pkg wazuh-agent-|WAZUH_CURRENT_OSX|-|WAZUH_REVISION_OSX|.arm64.pkg -target /

                  The installer deletes ``/tmp/wazuh_envs`` when it finishes.

            For additional deployment options such as agent group, see the :doc:`Deployment variables </user-manual/agent/agent-enrollment/deployment-variables/index>` section.

            .. note::

               To keep the token out of the shell history, install without the deployment variables, then enroll the agent from a token file, as :ref:`Troubleshooting Wazuh agent installation and startup <troubleshooting_agent_installation_macos>` describes.

         #. Start the Wazuh agent to complete the installation process:

            .. code-block:: console

               # launchctl bootstrap system /Library/LaunchDaemons/com.wazuh.agent.plist

            Check that the Wazuh agent is enrolled and connected:

            .. code-block:: console

               # grep ^status /Library/Ossec/var/run/wazuh-agentd.state
               # grep 'Token bootstrap: enrollment succeeded' /Library/Ossec/logs/ossec.log

            The first command prints ``status='connected'``. If it prints ``status='pending'`` or ``status='disconnected'``, wait 30 seconds and run it again.

         In the Wazuh dashboard, **Agents management** > **Summary** lists the agent as **Active**. Its first findings can take a few minutes to appear on a new deployment.

         The installation process is now complete, and the Wazuh agent is now successfully running on your macOS endpoint.

      .. group-tab:: GUI

         #. Download the package for your Mac: |macOS_intel_64| (Intel) or |macOS_arm64| (Apple Silicon). Run the downloaded file and follow the steps in the installation wizard. If you are not sure how to answer some of the prompts, use the default answers.

            .. thumbnail:: /images/installation/macos-agent.png
               :align: center
               :title: macOS agent installer
               :alt: macOS agent installer

         #. Enroll the Wazuh agent before you start it. An agent installed without an enrollment token doesn't start until you enroll it. Save the token you created in :ref:`Generate the enrollment token <generate_enrollment_token>` to a file, enroll the agent, and delete the file. Replace ``<TOKEN_FILE_PATH>`` with a file path, for example ``/var/root/wazuh-token``. Paste the token when the first command waits for it, then press Ctrl+D:

            .. code-block:: console

               # (umask 077 && cat > <TOKEN_FILE_PATH>)
               # /Library/Ossec/bin/wazuh-agent-auth --token-file <TOKEN_FILE_PATH>
               # rm -f <TOKEN_FILE_PATH>

         #. Start the Wazuh agent to complete the installation process:

            .. code-block:: console

               # launchctl bootstrap system /Library/LaunchDaemons/com.wazuh.agent.plist

            Check that the Wazuh agent is enrolled and connected:

            .. code-block:: console

               # grep ^status /Library/Ossec/var/run/wazuh-agentd.state
               # grep 'Token bootstrap: enrollment succeeded' /Library/Ossec/logs/ossec.log

            The first command prints ``status='connected'``. If it prints ``status='pending'`` or ``status='disconnected'``, wait 30 seconds and run it again.

         In the Wazuh dashboard, **Agents management** > **Summary** lists the agent as **Active**. Its first findings can take a few minutes to appear on a new deployment. The installation process is now complete, and the Wazuh agent is successfully running on your macOS endpoint.

By default, all agent files are stored in ``/Library/Ossec/`` after the installation.

.. _troubleshooting_agent_installation_macos:

Troubleshooting Wazuh agent installation and startup
----------------------------------------------------

If the Wazuh agent didn't enroll, check ``/Library/Ossec/logs/ossec.log``. The installer doesn't show the enrollment messages, but the Wazuh agent also writes them to this file. The cause is one of these:

-  ``No manager configured [INFO_NO_MANAGER]``: the token didn't reach the installer.
-  ``Deployment variables refused [ERR_BAD_TOKEN]``: the token changed when you copied it. The recovery then enrolls the agent under the endpoint's host name and without a group.
-  ``Enrollment-token bootstrap failed``: the Wazuh manager refused the enrollment. For example, the token was revoked, expired, or used up.
-  ``Duplicate name``: another agent already uses the name. The Wazuh agent keeps running and retries. Remove the other agent from the Wazuh manager, or edit ``<agent_name>`` inside ``<enrollment>`` in ``/Library/Ossec/etc/ossec.conf``, before the steps below.

In each case, stop the Wazuh agent, save a valid token to a file, enroll the agent, delete the file, and start the agent. Replace ``<TOKEN_FILE_PATH>`` with a file path, for example, ``/var/root/wazuh-token``. The second command waits for the token. Paste it, press **Enter**, and then press **Ctrl+D**.

.. code-block:: console
   :emphasize-lines: 2,3,4

   # launchctl bootout system /Library/LaunchDaemons/com.wazuh.agent.plist
   # (umask 077 && cat > <TOKEN_FILE_PATH>)
   # /Library/Ossec/bin/wazuh-agent-auth --token-file <TOKEN_FILE_PATH>
   # rm -f <TOKEN_FILE_PATH>
   # launchctl bootstrap system /Library/LaunchDaemons/com.wazuh.agent.plist

If you haven't started the Wazuh agent yet, for example because you installed it without the deployment variables, the first command prints ``Boot-out failed: 5: Input/output error``. You can ignore it.
