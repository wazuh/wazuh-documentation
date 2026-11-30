.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to give the Wazuh virtual machine (VM) a static IP address, reissue its certificates, and point enrolled Wazuh agents to a new address.

Changing the VM address
=======================

By default, the VM gets its address from DHCP at its first start, and its certificates include that address. Use this page to give the VM a static IP address. Also use it when the VM's address changes, or when agents reach the VM through another address.

.. _vm_set_static_ip_address:

Set a static IP address
-----------------------

The VM gets its addresses from DHCP. To give one of its network interfaces a static address, run the following steps in the VM as root.

#. Find the interface on the network you want to configure. Its ``inet`` line shows the address it has now:

   .. code-block:: console

      # ip -4 addr

   With the default single network adapter, the interface is ``eth0``. With more than one adapter, the interface names don't always follow the adapter order in your virtualization platform, so identify the interface by its address.

#. Create ``/etc/systemd/network/10-static.network`` with the following content. Replace ``<INTERFACE>``, ``<STATIC_IP>``, ``<PREFIX_LENGTH>``, ``<GATEWAY_IP>``, and ``<DNS_SERVER_IP>`` with your values:

   .. code-block:: ini
      :emphasize-lines: 2,4-6

      [Match]
      Name=<INTERFACE>
      [Network]
      Address=<STATIC_IP>/<PREFIX_LENGTH>
      Gateway=<GATEWAY_IP>
      DNS=<DNS_SERVER_IP>

   This file applies only to that interface. The other interfaces keep using DHCP through ``/etc/systemd/network/20-eth0.network``. Keep that file unchanged, because it matches every Ethernet interface. Keep the ``Gateway=`` and ``DNS=`` lines only if this interface is the VM's way to the Internet, as with the default single **Bridged Adapter**. On a network without a gateway, such as a VirtualBox host-only network, leave both lines out. Another interface already provides the default route and DNS, and a ``Gateway=`` line here adds a second default route that takes precedence.

#. Apply the change. An SSH session to the old address disconnects, so reconnect to the new address:

   .. code-block:: console

      # systemctl restart systemd-networkd

#. Reissue the certificates as described in the :ref:`vm_reissue_manager_certificates` and :ref:`vm_reissue_dashboard_certificate` sections. Agents and web browsers can then verify the VM at the new address.

.. _vm_reissue_manager_certificates:

Reissue the Wazuh manager certificates
--------------------------------------

Reissue the Wazuh manager certificates when the VM's address changes, or when agents reach it through another address, such as a NAT port forward. Until you do, agents can't verify the Wazuh manager. Creating an enrollment token for that address fails with ``ERROR 9025: Enrollment token refused: address not in certificate SAN``. The VM issues the agent listener certificate, ``/etc/wazuh-manager/certs/remoted.pem``, and the Wazuh manager API certificate, ``/etc/wazuh-manager/certs/apid.pem``, at its first start. Both name its hostname, the addresses its network interfaces have at that time, and loopback.

Reissue both certificates from the VM's own certificate authority. Run the following steps in the VM as root. Agents enrolled before the change keep trusting the Wazuh manager because the certificate authority stays the same.

#. Stop the Wazuh manager, then check that none of its processes are still running:

   .. code-block:: console

      # systemctl stop wazuh-manager
      # /var/wazuh-manager/bin/wazuh-manager-control status

   If any line ends in ``is running...``, stop them:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-control stop

#. List the addresses that agents and Wazuh manager API clients use to reach the VM. Set the following lines in ``/etc/wazuh-manager/local.env``, and create the file if it doesn't exist. Each key can appear only once, so if the file already has these keys, replace their values. Replace ``<NEW_ADDRESS>`` with the address. Prefix each entry with ``IP:`` for an IP address or ``DNS:`` for a hostname, and separate several entries with commas:

   .. code-block:: ini

      WAZUH_MANAGER_REMOTED_CERT_SANS=IP:<NEW_ADDRESS>
      WAZUH_MANAGER_APID_CERT_SANS=IP:<NEW_ADDRESS>

   The lists replace the addresses the VM discovers, and loopback is always added. For a NAT port forward, forward TCP port ``1517`` to the VM and list the address agents use. Then restrict the file to root:

   .. code-block:: console

      # chown root:root /etc/wazuh-manager/local.env
      # chmod 600 /etc/wazuh-manager/local.env

#. Move both current certificate pairs to a backup directory. A pair left in place keeps the old addresses.

   .. code-block:: console

      # mkdir -p /root/wazuh-certs-backup
      # mv /etc/wazuh-manager/certs/remoted.pem /etc/wazuh-manager/certs/remoted-key.pem /etc/wazuh-manager/certs/apid.pem /etc/wazuh-manager/certs/apid-key.pem /root/wazuh-certs-backup/

#. Issue the new certificates, then publish the certificate authority bundle to the agents:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --install
      # /var/wazuh-manager/bin/wazuh-manager-certs stamp

   The output includes a line that starts with ``resolve-credentials: /etc/wazuh-manager/certs/remoted.pem: issued;`` and lists the new address. If that line is missing, the certificate was not issued. Move the files in ``/root/wazuh-certs-backup/`` back to ``/etc/wazuh-manager/certs/`` and start the Wazuh manager.

#. Start the Wazuh manager:

   .. code-block:: console

      # systemctl start wazuh-manager

#. Create an enrollment token for the new address to confirm the change. The command now succeeds:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <NEW_ADDRESS>

Afterwards, point the agents enrolled before the change to the new address.

.. _vm_move_enrolled_agents:

Move enrolled agents to the new address
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh agents enrolled before the change keep their ID. Point each one to the new address with a token created with ``--no-credential``, which carries only the new address and the certificate authority. Running ``wazuh-agent-auth --certs-only`` with that token updates an enrolled agent without registering it again.

#. Run the following command in the VM as root. Replace ``<NEW_ADDRESS>`` with the new address, and copy the token, which is the first line of the output:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <NEW_ADDRESS> --no-credential

#. Point the Wazuh agent on each endpoint to the new address. Follow the steps for the endpoint's operating system.

   .. tabs::

      .. group-tab:: Linux

         As root, save the token to a file only root can read, for example, ``/root/token``, then run:

         .. code-block:: console

            # systemctl stop wazuh-agent
            # /var/ossec/bin/wazuh-agent-auth --token-file /root/token --certs-only
            # rm /root/token
            # systemctl start wazuh-agent

         The output of ``wazuh-agent-auth`` confirms the new address: ``etc/ossec.conf now points <manager><endpoint> at '<NEW_ADDRESS>'.``

      .. group-tab:: macOS

         As root, save the token to a file only root can read, for example, ``/var/root/token``, then run:

         .. code-block:: console

            # launchctl bootout system /Library/LaunchDaemons/com.wazuh.agent.plist
            # /Library/Ossec/bin/wazuh-agent-auth --token-file /var/root/token --certs-only
            # rm /var/root/token
            # launchctl bootstrap system /Library/LaunchDaemons/com.wazuh.agent.plist

         The output of ``wazuh-agent-auth`` confirms the new address: ``etc/ossec.conf now points <manager><endpoint> at '<NEW_ADDRESS>'.``

      .. group-tab:: Windows

         Run the following commands in PowerShell as an administrator. Replace ``<TOKEN>`` with the token:

         .. code-block:: powershell
            :emphasize-lines: 1

            > Set-Content -Path C:\token.txt -Value "<TOKEN>"
            > Stop-Service WazuhSvc
            > & "C:\Program Files (x86)\ossec-agent\wazuh-agent-auth.exe" --token-file C:\token.txt --certs-only
            > Remove-Item C:\token.txt
            > Start-Service WazuhSvc

         Write the token file with ``Set-Content`` as shown. A file with a byte order mark, such as one ``Out-File`` writes in Windows PowerShell, fails with ``invalid enrollment token: malformed token``. The output of ``wazuh-agent-auth.exe`` confirms the new address: ``ossec.conf now points <manager><endpoint> at '<NEW_ADDRESS>'.``

         Alternatively, open the **Manage Agent** GUI from the Start menu and select **Manage** > **Update CA**. Paste the token and click **OK**. Click **Yes** to stop the Wazuh agent service. When the message ``Trust anchor and manager address refreshed.`` appears, click **OK**, then click **Yes** to start the service.

.. _vm_reissue_dashboard_certificate:

Reissue the Wazuh dashboard certificate
---------------------------------------

After the VM's address changes, the web browser reports a name mismatch for the Wazuh dashboard. The certificate, ``/etc/wazuh-dashboard/certs/dashboard.pem``, names the hostname and all the addresses the VM had at its first start. To reissue it, run the following commands in the VM as root:

.. code-block:: console

   # systemctl stop wazuh-dashboard
   # rm -f /etc/wazuh-dashboard/certs/dashboard.pem /etc/wazuh-dashboard/certs/dashboard-key.pem
   # /usr/share/wazuh-dashboard/bin/resolve-credentials --install
   # systemctl start wazuh-dashboard

The new certificate covers the addresses the VM has now. To set the list yourself, add ``WAZUH_DASHBOARD_CERT_SANS`` to ``/etc/wazuh-dashboard/local.env`` before you run the commands, with an ``IP:`` or ``DNS:`` prefix on each entry. Restrict the file to root with ``chmod 600``. The Wazuh dashboard keeps its stored passwords.

