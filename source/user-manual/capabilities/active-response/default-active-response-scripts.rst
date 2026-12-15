.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn more about the active response scripts included with the default Wazuh installation

Default active response scripts
================================

Each Wazuh agent includes the scripts for its operating system: ``block-ip`` on every platform, and ``disable-account`` on Linux and macOS.

The ``block-ip`` executable attempts to use the available firewall mechanisms in a predefined order. If a firewall method is unavailable or unsupported on the endpoint, the executable automatically proceeds to the next available method.

Active responses act on finding fields, such as ``source.ip`` and ``user.name``, that can come from logs that local users or remote clients write. For example, any local user can run ``logger`` to write an authentication failure for any user name, and ``disable-account`` then acts on that name. Keep monitor queries as narrow as possible. Exclude trusted addresses with the ``allowlist`` option described in :ref:`Excluding IP addresses from active responses <active_response_allowlist>`. Prefer stateful active responses for ``block-ip`` and ``disable-account``, so that Wazuh reverts the action after the timeout.

.. _active_response_default_scripts_linux_unix:

Linux and Unix-based endpoints
--------------------------------

The table below lists the out-of-the-box active response scripts for Linux/Unix endpoints, located in the Wazuh agent ``/var/ossec/active-response/bin`` directory.

.. |block-ip| replace:: `block-ip <https://github.com/wazuh/wazuh/blob/v|WAZUH_CURRENT_TAG|/src/active-response/src/block-ip-unix.c>`__
.. |disable-account| replace:: `disable-account <https://github.com/wazuh/wazuh/blob/v|WAZUH_CURRENT_TAG|/src/active-response/src/disable-account.c>`__

+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| Name of script       | Description                                                                                                                                     |
+======================+=================================================================================================================================================+
| |block-ip|           | Blocks or unblocks an IP address. The order depends on the platform. On Linux: ``firewalld``, ``iptables`` or ``ip6tables``,                    |
|                      | ``/etc/hosts.deny``, then a null route. On FreeBSD: ``ipfw``, ``pf``, ``/etc/hosts.allow``, then a null route. On OpenBSD: ``pf``,              |
|                      | ``/etc/hosts.deny``, then a null route. On NetBSD: ``npf``, ``/etc/hosts.deny``, then a null route. ``block-ip`` uses ``pf`` only when ``pf`` is|
|                      | enabled, and ``npf`` only when filtering is active and the ``wazuh_blacklist`` table exists. For ``pf``, add rules that block the addresses in  |
|                      | the ``wazuh_fwtable`` table.                                                                                                                    |
+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| |disable-account|    | Disables or re-enables a user account, using ``passwd -l/passwd -u`` on Linux.                                                                  |
+----------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+

.. _active_response_default_scripts_macos:

macOS endpoints
-----------------

The table below lists the out-of-the-box active response scripts for macOS endpoints, located in the Wazuh agent ``/Library/Ossec/active-response/bin`` directory.

.. |block-ip-macos| replace:: `block-ip <https://github.com/wazuh/wazuh/blob/v|WAZUH_CURRENT_TAG|/src/active-response/src/block-ip-macos.c>`__

+----------------------+----------------------------------------------------------------------------------------------------+
| Name of script       | Description                                                                                        |
+======================+====================================================================================================+
| |block-ip-macos|     | Blocks or unblocks an IP address. On macOS, it tries pf and then a blackhole route. It uses pf     |
|                      | only when pf is enabled and has a ``wazuh_fwtable`` table with rules that block the addresses in   |
|                      | it.                                                                                                |
+----------------------+----------------------------------------------------------------------------------------------------+
| |disable-account|    | Disables or re-enables a user account, using ``pwpolicy -disableuser``/``pwpolicy -enableuser`` on |
|                      | macOS.                                                                                             |
+----------------------+----------------------------------------------------------------------------------------------------+

.. _active_response_default_scripts_windows:

Windows endpoints
-------------------

The table below lists out-of-the-box scripts for Windows endpoints, located in the Wazuh agent ``C:\Program Files (x86)\ossec-agent\active-response\bin`` directory.

.. |block-ip-exe| replace:: `block-ip.exe <https://github.com/wazuh/wazuh/blob/v|WAZUH_CURRENT_TAG|/src/active-response/src/block-ip-windows.c>`__

+----------------------+----------------------------------------------------------------------------------------------------------------------------------+
| Name of script       | Description                                                                                                                      |
+======================+==================================================================================================================================+
| |block-ip-exe|       | Blocks or unblocks an IP address. It adds Windows Firewall rules with ``netsh advfirewall``. It has no fallback, so              |
|                      | Windows Firewall must be on for the networks in use.                                                                             |
+----------------------+----------------------------------------------------------------------------------------------------------------------------------+
