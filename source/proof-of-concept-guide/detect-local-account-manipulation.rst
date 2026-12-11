.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to detect a new local account and its addition to an administrator group on Linux and Windows endpoints with Wazuh in the Proof of Concept guide.

Detecting local account manipulation
====================================

Threat actors often create a local account and add it to an administrator group to keep access to a compromised endpoint. The standard ``system-auth`` and ``windows`` integrations decode account management events from Linux authentication logs and the Windows Security event log into the same fields. The ``normalized-identity`` rules then generate the same findings on both platforms.

In this use case, you create a local account on each endpoint, give it administrator rights, and check the findings.

Endpoints
---------

This use case needs one monitored Ubuntu endpoint and one monitored Windows Server endpoint with the Wazuh agent installed.

+---------------------+------------------------------------------------------------------------+
| Endpoint            | Role                                                                   |
+=====================+========================================================================+
| Ubuntu 24.04        | You create a local account and add it to the ``sudo`` group.           |
+---------------------+------------------------------------------------------------------------+
| Windows Server 2022 | You create a local account and add it to the ``Administrators`` group. |
+---------------------+------------------------------------------------------------------------+

Configuration
-------------

You don't change any configuration. By default, the Wazuh agent on the Ubuntu endpoint reads the systemd journal, and the agent on the Windows Server endpoint reads the Security event channel.

.. _poc_local_account_manipulation_verify_data_ingestion:

Verify data ingestion
---------------------

Windows Server logs account changes only when the **User Account Management** and **Security Group Management** audit subcategories are on. They're on by default. Check them in PowerShell with administrator privileges on the Windows Server endpoint:

.. code-block:: ps1con

   > auditpol /get /subcategory:"User Account Management","Security Group Management"

Both subcategories show ``Success`` in the **Setting** column. If one shows ``No Auditing``, turn it on:

.. code-block:: ps1con

   > auditpol /set /subcategory:"User Account Management" /success:enable
   > auditpol /set /subcategory:"Security Group Management" /success:enable

Attack emulation
----------------

Ubuntu endpoint
^^^^^^^^^^^^^^^

#. Create a local account named ``poc-user``:

   .. code-block:: console

      $ sudo useradd -m -s /bin/bash poc-user

#. Add the account to the ``sudo`` group, which gives it administrator rights:

   .. code-block:: console

      $ sudo usermod -aG sudo poc-user

#. Check the group membership:

   .. code-block:: console

      $ id poc-user

   The output ends with ``27(sudo)``.

Windows Server endpoint
^^^^^^^^^^^^^^^^^^^^^^^

Run these commands in PowerShell with administrator privileges.

#. Create a local account named ``poc-user``:

   .. code-block:: ps1con

      > net user poc-user '<PASSWORD>' /add

   Replace ``<PASSWORD>`` with a password of up to 14 characters that meets the password policy of the endpoint.

#. Add the account to the ``Administrators`` group:

   .. code-block:: ps1con

      > net localgroup Administrators poc-user /add

#. Check the group membership:

   .. code-block:: ps1con

      > net localgroup Administrators

The list of members includes ``poc-user``.

View the findings
-----------------

You see ``New user account created`` and ``User added to privileged group`` findings for both endpoints a few minutes after you run the commands.

#. In the Wazuh dashboard, go to **Threat intelligence** > **Threat Hunting** and click the **Findings** tab.

#. Enter ``event.action: user-created or event.action: user-added-to-group`` in the search bar and click **Update**.

   .. thumbnail:: /images/poc/local-account-manipulation-findings.png
      :title: Account creation and group membership findings
      :alt: Findings tab listing the user created and user added to group findings for the Ubuntu and Windows Server endpoints
      :align: center
      :width: 80%

Expand a ``User added to privileged group`` finding to see the group in ``group.name`` and the endpoint in ``wazuh.agent.name``.

Troubleshooting
---------------

Run these checks when the expected findings don't appear.

+---------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| What to check                               | How to check it                                                                                                                                                                        | If it fails                                                                                                                                                                                                                                                                                                                                       |
+=============================================+========================================================================================================================================================================================+===================================================================================================================================================================================================================================================================================================================================================+
| The Ubuntu account is in the ``sudo`` group | On the Ubuntu endpoint, run ``id poc-user``. The output ends with ``27(sudo)``.                                                                                                        | If ``id poc-user`` prints ``no such user``, run ``sudo useradd -m -s /bin/bash poc-user``. Then run ``sudo usermod -aG sudo poc-user`` and check the group membership again.                                                                                                                                                                      |
+---------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The Windows events exist                    | On the Windows Server endpoint, open **Event Viewer** > **Windows Logs** > **Security**. Event IDs 4720 and 4732 are listed for ``poc-user``.                                          | Run ``auditpol /get /subcategory:"User Account Management","Security Group Management"``. If one shows ``No Auditing``, turn it on with the ``auditpol /set`` commands from :ref:`Verify data ingestion <poc_local_account_manipulation_verify_data_ingestion>`, delete the account with ``net user poc-user /delete``, and run the attack again. |
+---------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Events reach Wazuh                          | In the Wazuh dashboard, go to **Explore** > **Discover**, select the ``wazuh-events-v5*`` index pattern, and search for ``related.user: poc-user``. Events from both endpoints appear. | Check that both agents are **Active** in **Agents management** > **Summary**. Restart an inactive agent with ``sudo systemctl restart wazuh-agent`` on the Ubuntu endpoint or ``Restart-Service -Name WazuhSvc`` on the Windows Server endpoint.                                                                                                  |
+---------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| The integrations are enabled                | In the Wazuh dashboard, go to **Ruleset management** > **Overview** and select the **Standard** space. ``system-auth``, ``windows``, and ``normalized-identity`` show as enabled.      | Select the missing integration, click **Actions**, and select **Enable**. Then run the attack again. While it's off, Wazuh drops the events without any message.                                                                                                                                                                                  |
+---------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

Clean up
--------

Restore your lab snapshot, or complete these steps.

#. On the Ubuntu endpoint, delete the account and its home directory:

   .. code-block:: console

      $ sudo userdel -r poc-user

   The command might print ``userdel: poc-user mail spool (/var/mail/poc-user) not found``. You can ignore the message.

#. On the Windows Server endpoint, in PowerShell with administrator privileges, delete the account:

   .. code-block:: ps1con

      > net user poc-user /delete

Wazuh generates ``User account poc-user deleted`` findings for both deletions.
