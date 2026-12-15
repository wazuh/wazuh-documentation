.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Follow these steps to enroll a Windows endpoint through the Wazuh agent configuration method.

Enroll a Windows endpoint through agent configuration
=====================================================

Follow these steps to enroll a Windows endpoint through the Wazuh agent configuration method.

The Wazuh agent must already be installed without ``WAZUH_ENROLLMENT_TOKEN``, as described in :doc:`Installing without a token </user-manual/agent/agent-enrollment/deployment-variables/installing-without-token>`. See :doc:`Enrollment through agent configuration <index>` for the other requirements.

#. Use an administrator account to modify the Wazuh agent configuration file. For this guide, the examples use the 64-bit installation path: ``C:\Program Files (x86)\ossec-agent\ossec.conf``

   -  Add the Wazuh manager IP address or fully qualified domain name (FQDN). Replace the ``0.0.0.0:1517/wazuh-manager/`` value that the package writes in ``<endpoint>``. Set ``<WAZUH_MANAGER_ADDRESS>`` to the IP address or FQDN only. The Wazuh agent adds the default port, ``1517``, and path, ``wazuh-manager``.

      .. code-block:: xml
         :emphasize-lines: 4

         <ossec_config>
           <agent>
             <manager>
               <endpoint><WAZUH_MANAGER_ADDRESS></endpoint>
             </manager>
           </agent>
         </ossec_config>

   -  Store the enrollment password in ``C:\Program Files (x86)\ossec-agent\authd.pass``. For the steps, see the :doc:`Enroll Wazuh agents with password authentication </user-manual/agent/agent-enrollment/security-options/using-password-authentication>` section.

   -  (Recommended) Configure the certificate authority (CA) that signs the Wazuh manager certificate, so that the Wazuh agent verifies the identity of the Wazuh manager. Copy the CA certificate to the endpoint. By default, it's ``/etc/wazuh-manager/certs/root-ca.pem`` on the Wazuh manager. To download it on the endpoint, run the following command. The ``-k`` option skips the certificate check for this download only. To avoid it, copy the file from the Wazuh manager instead. To check the downloaded file, run ``(Get-PfxCertificate -FilePath "C:\<PATH_TO>\root-ca.pem").GetCertHashString("SHA256")`` in PowerShell on the endpoint. On the Wazuh manager, run ``openssl x509 -in /etc/wazuh-manager/certs/root-ca.pem -noout -fingerprint -sha256``. Both print the same SHA-256 fingerprint, the second with colons. The Wazuh manager CA bundle updates only the default trust anchor, ``certs\root-ca.pem`` in the Wazuh agent installation directory, never a CA file at a path that you choose. If the Wazuh manager CA changes, replace that file by hand.

      .. code-block:: pwsh-session

         > curl.exe -k -o "C:\<PATH_TO>\root-ca.pem" https://<WAZUH_MANAGER_ADDRESS>:1517/wazuh-manager/cacerts

      Then add the following to the Wazuh agent configuration file:

      .. code-block:: xml
         :emphasize-lines: 4

         <ossec_config>
           <agent>
             <ssl>
               <certificate_authorities>C:\<PATH_TO>\root-ca.pem</certificate_authorities>
               <verification_mode>full</verification_mode>
             </ssl>
           </agent>
         </ossec_config>

   -  (Optional) Add enrollment parameters.

      .. code-block:: xml
         :emphasize-lines: 4,5

         <ossec_config>
           <agent>
             <enrollment>
               <agent_name>EXAMPLE_NAME</agent_name>
               <groups>GROUP1,GROUP2,GROUP3</groups>
               ...
             </enrollment>
           </agent>
         </ossec_config>

      These optional enrollment parameters provide the Wazuh agent with specific information during enrollment. Some common enrollment parameters are:

      -  ``<agent_name>EXAMPLE_NAME</agent_name>``: Specifies the name that the Wazuh agent uses during enrollment. If you do not configure this setting, the Wazuh agent uses the endpoint hostname.
      -  ``<groups>GROUP1,GROUP2,GROUP3</groups>``: Specifies the groups that the Wazuh agent joins during enrollment. Enrollment fails if you specify a group that does not exist. Create the required group on the Wazuh manager before you use the ``<groups>`` setting. For more information, see :doc:`Group agents </user-manual/agent/agent-management/grouping-agents>`.

      More optional enrollment parameters and their usage can be found in the :ref:`Wazuh agent configuration reference <reference_ossec_agent_enrollment>`.

#. Restart the Wazuh agent to make the changes effective.

   .. tabs::

      .. group-tab:: PowerShell (as an administrator):

         .. code-block:: pwsh-session

            > Restart-Service -Name WazuhSvc

      .. group-tab:: CMD (as an administrator):

         .. code-block:: doscon

            > net stop WazuhSvc
            > net start WazuhSvc

#. In the Wazuh dashboard, click the upper-left menu icon and go to **Agents management** > **Summary**. The Wazuh agent shows the Active status.

   .. thumbnail:: /images/manual/agent/windows-check-newly-enrolled.png
      :title: Check newly enrolled Wazuh agent - Windows
      :alt: Check newly enrolled Wazuh agent - Windows
      :align: center
      :width: 80%
