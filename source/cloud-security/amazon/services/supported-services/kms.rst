.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to monitor AWS Key Management Service (KMS) management events with Wazuh by collecting them from the AWS CloudTrail logs stored in an S3 bucket.

AWS Key Management Service (KMS)
================================

`AWS Key Management Service <https://aws.amazon.com/kms/>`__ (KMS) lets you create and manage the keys that encrypt your data across AWS services. Wazuh raises a finding when someone changes a KMS key, such as creating, disabling, or scheduling its deletion.

AWS configuration
-----------------

AWS CloudTrail records AWS KMS management events, such as ``CreateKey``, ``CreateAlias``, ``DisableKey``, and ``ScheduleKeyDeletion``, as API calls. Wazuh reads these events from the S3 bucket where CloudTrail stores its logs. A CloudTrail trail is all you need. If you already collect AWS CloudTrail logs with Wazuh, the KMS events are already included. The following diagram shows how AWS KMS events reach the Wazuh agent through AWS CloudTrail and an S3 bucket.

.. thumbnail:: /images/cloud-security/aws/kms/key.png
   :title: AWS KMS events reaching Wazuh through AWS CloudTrail and an S3 bucket
   :alt: AWS KMS events reaching Wazuh through AWS CloudTrail and an S3 bucket
   :align: center
   :width: 80%

CloudTrail trail for AWS KMS events
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If you don't have a CloudTrail trail that logs management events yet, create one as described in :doc:`AWS CloudTrail configuration </cloud-security/amazon/services/supported-services/cloudtrail>`. In the trail settings, under **Event type**, make sure **Exclude AWS KMS events** isn't selected. If the trail uses SSE-KMS encryption, keep the ``KMSDecrypt`` statement in the policies below to let Wazuh decrypt the logs.

.. _kms_policy_configuration:

Policy configuration
^^^^^^^^^^^^^^^^^^^^

Follow the :ref:`creating an AWS policy <creating_an_AWS_policy>` guide to create a policy using the Amazon Web Services console.

To allow an AWS user to use the Wazuh module for AWS with read-only permissions, the user must have a policy like the following attached:

.. code-block:: json
   :emphasize-lines: 12,13,20

   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Sid": "VisualEditor0",
               "Effect": "Allow",
               "Action": [
                   "s3:GetObject",
                   "s3:ListBucket"
               ],
               "Resource": [
                   "arn:aws:s3:::<WAZUH_AWS_BUCKET>/*",
                   "arn:aws:s3:::<WAZUH_AWS_BUCKET>"
               ]
           },
           {
               "Sid": "KMSDecrypt",
               "Effect": "Allow",
               "Action": "kms:Decrypt",
               "Resource": "arn:aws:kms:<REGION>:<ACCOUNT_ID>:key/<KEY_ID>"
           }
       ]
   }

To delete the log files after Wazuh collects them, use the following policy instead:

.. code-block:: json
   :emphasize-lines: 13,14,21

   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Sid": "VisualEditor0",
               "Effect": "Allow",
               "Action": [
                   "s3:GetObject",
                   "s3:ListBucket",
                   "s3:DeleteObject"
               ],
               "Resource": [
                   "arn:aws:s3:::<WAZUH_AWS_BUCKET>/*",
                   "arn:aws:s3:::<WAZUH_AWS_BUCKET>"
               ]
           },
           {
               "Sid": "KMSDecrypt",
               "Effect": "Allow",
               "Action": "kms:Decrypt",
               "Resource": "arn:aws:kms:<REGION>:<ACCOUNT_ID>:key/<KEY_ID>"
           }
       ]
   }

.. note::

   ``<WAZUH_AWS_BUCKET>`` is a placeholder. Replace it with the actual name of the bucket from which you want to retrieve logs. If your trail encrypts its log files with SSE-KMS, replace ``<REGION>``, ``<ACCOUNT_ID>``, and ``<KEY_ID>`` in the ``KMSDecrypt`` statement with the values of that KMS key. Otherwise, remove the ``KMSDecrypt`` statement.

Wazuh deletes the log files from the bucket only if you set ``remove_from_bucket`` to ``yes`` in the bucket configuration. This option is off by default and isn't in the sample configuration. You need the second policy only if you turn it on.

After creating a policy, you can attach it directly to a user or to a group the user belongs to. In :ref:`attaching a policy to an IAM user group <attaching_policy_to_IAM_user_group>`, you see how to attach a policy to a group. More information on using other methods is available in the `AWS documentation <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_change-permissions.html#users_change_permissions-add-console>`__.

Configure Wazuh to process AWS KMS logs
---------------------------------------

#. Make sure that the AWS integrations are enabled on the Wazuh dashboard, as described in :doc:`Enable AWS integration on the Wazuh dashboard </cloud-security/amazon/services/prerequisites/enabling-integration>`.

#. Add the following :doc:`Wazuh module for AWS </user-manual/reference/ossec-conf/wodle-s3>` configuration to the ``/var/ossec/etc/ossec.conf`` file on the Wazuh agent. Replace ``<WAZUH_AWS_BUCKET>`` with the name of the S3 bucket that stores your CloudTrail logs. If this agent already reads that bucket with a ``<bucket type="cloudtrail">`` block, you don't need another one. If the file already has a ``<wodle name="aws-s3">`` block, add only the ``<bucket>`` section to it:

   .. code-block:: xml
      :emphasize-lines: 7

      <wodle name="aws-s3">
        <disabled>no</disabled>
        <interval>10m</interval>
        <run_on_start>yes</run_on_start>
        <skip_on_error>yes</skip_on_error>
        <bucket type="cloudtrail">
          <name><WAZUH_AWS_BUCKET></name>
          <aws_profile>default</aws_profile>
        </bucket>
      </wodle>

   .. note::

      This example uses the ``aws_profile`` authentication parameter. Check the :doc:`Configure AWS credentials </cloud-security/amazon/services/prerequisites/credentials>` section to learn more about the different authentication options and how to use them.

#. Save the changes and restart the Wazuh agent service to apply the changes.

   .. code-block:: console

      # systemctl restart wazuh-agent

KMS use case
------------

Monitoring KMS key management events
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When someone manages a KMS key, Wazuh raises one of these findings in **Amazon Web Services** > **Findings**:

-  AWS KMS key created (``CreateKey``)
-  AWS KMS alias created (``CreateAlias``)
-  AWS KMS key disabled or deletion cancelled (``DisableKey``, ``CancelKeyDeletion``)
-  AWS KMS key deletion scheduled (``ScheduleKeyDeletion``)

.. thumbnail:: /images/cloud-security/aws/kms/1-monitoring-kms-key-usage.png
   :title: AWS KMS key management findings
   :alt: AWS KMS key management findings
   :align: center
   :width: 80%

You can expand the finding to see more information, such as the key policy, encryption type, and other details about the affected key.

.. thumbnail:: /images/cloud-security/aws/kms/2-monitoring-kms-key-usage.png
   :title: Details of an AWS KMS key management finding
   :alt: Details of an AWS KMS key management finding
   :align: center
   :width: 80%
