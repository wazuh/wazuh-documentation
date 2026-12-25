.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Follow these steps to upgrade the Wazuh agent to the latest available version on Solaris endpoints.


Upgrading Wazuh agents on Solaris endpoints
===========================================

Select your Solaris version and follow the steps to upgrade the Wazuh agent on Solaris endpoints.

.. tabs::

   .. group-tab:: Solaris 11

      #. Download the latest Solaris 11 installer. Choose one option depending on the host architecture.

         * `Solaris 11 i386 installer <https://packages.wazuh.com/|WAZUH_CURRENT_MAJOR_SOLARIS11_i386|/solaris/i386/11/wazuh-agent_v|WAZUH_CURRENT_SOLARIS11_i386|-sol11-i386.p5p>`_

         * `Solaris 11 sparc installer <https://packages.wazuh.com/|WAZUH_CURRENT_MAJOR_SOLARIS11_SPARC|/solaris/sparc/11/wazuh-agent_v|WAZUH_CURRENT_SOLARIS11_SPARC|-sol11-sparc.p5p>`_

      #. Stop the Wazuh agent.

         .. code-block:: console

            # /var/ossec/bin/wazuh-control stop


      #. Upgrade the Wazuh agent. Choose one option depending on the host architecture.

         * Solaris 11 i386:

            .. code-block:: console

               # pkg install -g wazuh-agent_v|WAZUH_CURRENT_SOLARIS11_i386|-sol11-i386.p5p wazuh-agent

         * Solaris 11 sparc:

            .. code-block:: console

               # pkg install -g wazuh-agent_v|WAZUH_CURRENT_SOLARIS11_SPARC|-sol11-sparc.p5p wazuh-agent


      #. Start the Wazuh agent.

         .. code-block:: console

            # /var/ossec/bin/wazuh-control start


   .. group-tab:: Solaris 10

      #. Download the latest Solaris 10 installer. Choose one option depending on the host architecture.

         * `Solaris 10 i386 installer <https://packages.wazuh.com/|WAZUH_CURRENT_MAJOR_SOLARIS10_i386|/solaris/i386/10/wazuh-agent_v|WAZUH_CURRENT_SOLARIS10_i386|-sol10-i386.pkg>`_

         * `Solaris 10 sparc installer <https://packages.wazuh.com/|WAZUH_CURRENT_MAJOR_SOLARIS10_SPARC|/solaris/sparc/10/wazuh-agent_v|WAZUH_CURRENT_SOLARIS10_SPARC|-sol10-sparc.pkg>`_

      #. Stop the Wazuh agent.

         .. code-block:: console

            # /var/ossec/bin/wazuh-control stop


      #. Backup the ``/var/ossec/etc/ossec.conf`` and ``/var/ossec/etc/client.keys`` files.

           .. code-block:: console

             # cp /var/ossec/etc/ossec.conf $HOME/ossec.conf.bk
             # cp /var/ossec/etc/client.keys $HOME/client.keys.bk
             # ls -l $HOME/ossec.conf.bk $HOME/client.keys.bk

         The default shell of the root user on Solaris 10 is ``/sbin/sh``, which doesn't expand ``~``. Verify that both backup files exist before continuing, because the next steps delete ``/var/ossec``.


      #. Remove the Wazuh agent.

         .. code-block:: console

            # pkgrm wazuh-agent

      #. Remove previous installation folder.

         .. code-block:: console

            # rm -rf /var/ossec

      #. Install the Wazuh agent. Choose one option depending on the host architecture.

         * Solaris 10 i386:

            .. code-block:: console

               # pkgadd -d wazuh-agent_v|WAZUH_CURRENT_SOLARIS10_i386|-sol10-i386.pkg wazuh-agent

         * Solaris 10 sparc:

            .. code-block:: console

               # pkgadd -d wazuh-agent_v|WAZUH_CURRENT_SOLARIS10_SPARC|-sol10-sparc.pkg wazuh-agent


      #. Restore the ``/var/ossec/etc/ossec.conf`` and ``/var/ossec/etc/client.keys`` files.

         .. code-block:: console

            # mv $HOME/ossec.conf.bk /var/ossec/etc/ossec.conf
            # chown root:wazuh /var/ossec/etc/ossec.conf
            # mv $HOME/client.keys.bk /var/ossec/etc/client.keys
            # chown root:wazuh /var/ossec/etc/client.keys


      #. Start the Wazuh agent.

         .. code-block:: console

            # /var/ossec/bin/wazuh-control start
