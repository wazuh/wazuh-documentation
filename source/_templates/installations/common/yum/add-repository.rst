.. Copyright (C) 2015, Wazuh, Inc.

#. Import the GPG key:

   .. code-block:: console

      # rpm --import |WAZUH_GPG_KEY_URL|

#. Add the repository:

   -  For RHEL-compatible systems version 7 and earlier, use the following command:

      .. code-block:: console

         # echo -e '[wazuh]\ngpgcheck=1\ngpgkey=|WAZUH_GPG_KEY_URL|\nenabled=1\nname=EL-$releasever - Wazuh\nbaseurl=|WAZUH_PACKAGES_URL|/5.x/yum/\nprotect=1' | tee /etc/yum.repos.d/wazuh.repo

   -  For RHEL-compatible systems version 8 and later, use the following command:

      .. code-block:: console

         # echo -e '[wazuh]\ngpgcheck=1\ngpgkey=|WAZUH_GPG_KEY_URL|\nenabled=1\nname=EL-$releasever - Wazuh\nbaseurl=|WAZUH_PACKAGES_URL|/5.x/yum/\npriority=1' | tee /etc/yum.repos.d/wazuh.repo

.. End of include file
