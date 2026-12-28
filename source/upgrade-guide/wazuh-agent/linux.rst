
.. Copyright (C) 2015, Wazuh, Inc.
.. meta::
  :description: Follow these steps to upgrade the Wazuh agent to the latest available version on Linux endpoints.


Upgrading Wazuh agents on Linux endpoints
=========================================

Select your package manager and follow the instructions to upgrade the Wazuh agent locally.

.. note:: You need root user privileges to run all the commands described below.

.. tabs::

   .. group-tab:: APT

      #. Install the GPG key.

         .. code-block:: console

            # curl -s https://packages.wazuh.com/key/GPG-KEY-WAZUH | gpg --no-default-keyring --keyring gnupg-ring:/usr/share/keyrings/wazuh.gpg --import && chmod 644 /usr/share/keyrings/wazuh.gpg

      #. Add the Wazuh repository.

         .. code-block:: console

            # echo "deb [signed-by=/usr/share/keyrings/wazuh.gpg] https://packages.wazuh.com/4.x/apt/ stable main" | tee -a /etc/apt/sources.list.d/wazuh.list

      #. Upgrade the Wazuh agent to the latest version.

         .. code-block:: console

            # apt-get update
            # apt-get install wazuh-agent|WAZUH_AGENT_DEB_PKG_INSTALL|

         .. note::

            During the upgrade, ``dpkg`` can ask what to do with the ``/etc/systemd/system/wazuh-agent.service`` configuration file, which is reported as ``Deleted (by you or by a script) since installation``. Keep the default answer, ``N``. The Wazuh agent runs from the unit file in ``/usr/lib/systemd/system/``, not from the deleted copy. The ``-y`` option and ``DEBIAN_FRONTEND=noninteractive`` don't answer this question.

            For unattended upgrades, pass the default answer to ``dpkg`` with the ``--force-confdef`` option:

            .. code-block:: console

               # apt-get install -o Dpkg::Options::=--force-confdef wazuh-agent|WAZUH_AGENT_DEB_PKG_INSTALL|

            If the upgrade stopped at this question, finish it with the following command:

            .. code-block:: console

               # dpkg --configure -a --force-confdef


      #. It is recommended to disable the Wazuh repository in order to avoid undesired upgrades and compatibility issues as the Wazuh agent should always be in the same or an older version than the Wazuh manager. Skip this step if the package is set to a ``hold`` state.

         .. code-block:: console

            # sed -i "s/^deb/#deb/" /etc/apt/sources.list.d/wazuh.list
            # apt-get update

      .. note::

         For Debian 7, 8, and Ubuntu 14 systems import the GPG key and add the Wazuh repository (steps 1 and 2) using the following commands.

         .. code-block:: console

            # apt-get install gnupg apt-transport-https
            # curl -s https://packages.wazuh.com/key/GPG-KEY-WAZUH | apt-key add -
            # echo "deb https://packages.wazuh.com/4.x/apt/ stable main" | tee -a /etc/apt/sources.list.d/wazuh.list

   .. group-tab:: Yum

      #. Import the GPG key.

         .. code-block:: console

            # rpm --import https://packages.wazuh.com/key/GPG-KEY-WAZUH

      #. Add the Wazuh repository.

         .. code-block:: console

            # cat > /etc/yum.repos.d/wazuh.repo << EOF
            [wazuh]
            gpgcheck=1
            gpgkey=https://packages.wazuh.com/key/GPG-KEY-WAZUH
            enabled=1
            name=EL-\$releasever - Wazuh
            baseurl=https://packages.wazuh.com/4.x/yum/
            protect=1
            EOF

      #. Clean the YUM cache.

         .. code-block:: console

            # yum clean all

      #. Upgrade the Wazuh agent to the latest version.

         .. code-block:: console

            # yum upgrade wazuh-agent|WAZUH_AGENT_RPM_PKG_INSTALL|

      #. It is recommended to disable the Wazuh repository in order to avoid undesired upgrades and compatibility issues as the Wazuh agent should always be in the same or an older version than the Wazuh manager.

         .. code-block:: console

            # sed -i "s/^enabled=1/enabled=0/" /etc/yum.repos.d/wazuh.repo

   .. group-tab:: DNF

      #. Import the GPG key.

         .. code-block:: console

            # rpm --import https://packages.wazuh.com/key/GPG-KEY-WAZUH

      #. Add the Wazuh repository.

         .. code-block:: console

            # cat > /etc/yum.repos.d/wazuh.repo << EOF
            [wazuh]
            gpgcheck=1
            gpgkey=https://packages.wazuh.com/key/GPG-KEY-WAZUH
            enabled=1
            name=EL-\$releasever - Wazuh
            baseurl=https://packages.wazuh.com/4.x/yum/
            priority=1
            EOF

      #. Clean the DNF cache.

         .. code-block:: console

            # dnf clean all

      #. Upgrade the Wazuh agent to the latest version.

         .. code-block:: console

            # dnf upgrade wazuh-agent|WAZUH_AGENT_RPM_PKG_INSTALL|

      #. It is recommended to disable the Wazuh repository in order to avoid undesired upgrades and compatibility issues as the Wazuh agent should always be in the same or an older version than the Wazuh manager.

         .. code-block:: console

            # sed -i "s/^enabled=1/enabled=0/" /etc/yum.repos.d/wazuh.repo

   .. group-tab:: ZYpp

      #. Import the GPG key.

         .. code-block:: console

            # rpm --import https://packages.wazuh.com/key/GPG-KEY-WAZUH

      #. Add the Wazuh repository.

         .. code-block:: console

            # cat > /etc/zypp/repos.d/wazuh.repo <<\EOF
            [wazuh]
            gpgcheck=1
            gpgkey=https://packages.wazuh.com/key/GPG-KEY-WAZUH
            enabled=1
            name=EL-$releasever - Wazuh
            baseurl=https://packages.wazuh.com/4.x/yum/
            protect=1
            EOF

      #. Refresh the repository.

         .. code-block:: console

            # zypper refresh

      #. Upgrade the Wazuh agent to the latest version.

         .. code-block:: console

            # zypper update wazuh-agent|WAZUH_AGENT_ZYPP_PKG_INSTALL|

      #. It is recommended to disable the Wazuh repository to avoid undesired upgrades and compatibility issues as the Wazuh agent should always be in the same or an older version than the Wazuh manager.

         .. code-block:: console

            # sed -i "s/^enabled=1/enabled=0/" /etc/zypp/repos.d/wazuh.repo
