.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: The wazuh-manager-modulesd program runs the Wazuh manager module manager service, which loads and coordinates Wazuh manager modules.

.. _wazuh_manager_modulesd:

wazuh-manager-modulesd
=========================

The ``wazuh-manager-modulesd`` executable runs the Wazuh manager module manager service.

The module manager service loads, manages, and coordinates the execution of Wazuh manager modules. These modules extend the functionality of the Wazuh manager by providing additional capabilities and background services.

On the Wazuh manager, it runs modules such as vulnerability detection, the inventory sync server, database sync, and the recurring manager tasks. Their tuning options are in Internal configuration.

+-------------+---------------------------------------------------------------------------------+
| Option      | Description                                                                     |
+=============+=================================================================================+
| -c <config> | Specifies the configuration file to use. The default is                         |
|             | /etc/wazuh-manager/wazuh-manager.conf.                                          |
+-------------+---------------------------------------------------------------------------------+
| -d          | Increases the debug level. Repeat the option to further increase the verbosity. |
+-------------+---------------------------------------------------------------------------------+
| -f          | Runs the daemon in the foreground.                                              |
+-------------+---------------------------------------------------------------------------------+
| -h          | Displays the help message and exits.                                            |
+-------------+---------------------------------------------------------------------------------+
| -t          | Tests the configuration and exits.                                              |
+-------------+---------------------------------------------------------------------------------+
| -u <user>   | Specifies the user under which the daemon runs. The default is wazuh-manager.   |
+-------------+---------------------------------------------------------------------------------+
| -V          | Displays version information.                                                   |
+-------------+---------------------------------------------------------------------------------+
