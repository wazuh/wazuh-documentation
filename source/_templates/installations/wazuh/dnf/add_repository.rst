.. Copyright (C) 2015, Wazuh, Inc.

#. Import the GPG key:

   .. code-block:: console

      # rpm --import |WAZUH_GPG_KEY_URL|

#. Add the repository:

   .. code-block:: console

      # cat > /etc/yum.repos.d/wazuh.repo << EOF
      [wazuh]
      gpgcheck=1
      gpgkey=|WAZUH_GPG_KEY_URL|
      enabled=1
      name=EL-\$releasever - Wazuh
      baseurl=|WAZUH_PACKAGES_URL|/5.x/yum/
      priority=1
      EOF

.. End of include file
