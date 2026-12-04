.. Copyright (C) 2015, Wazuh, Inc.

#. Install the following packages if missing:

    .. code-block:: console

      # apt-get update && apt-get install -y gnupg apt-transport-https curl

#. Install the GPG key:

    .. code-block:: console

      # curl -s |WAZUH_GPG_KEY_URL| | gpg --no-default-keyring --keyring gnupg-ring:/usr/share/keyrings/wazuh.gpg --import && chmod 644 /usr/share/keyrings/wazuh.gpg

#. Add the repository:

    .. code-block:: console

       # echo "deb [signed-by=/usr/share/keyrings/wazuh.gpg] |WAZUH_PACKAGES_URL|/5.x/apt/ |WAZUH_APT_SUITE| main" | tee -a /etc/apt/sources.list.d/wazuh.list

#. Update the packages information:

    .. code-block:: console

      # apt-get update

.. End of include file
