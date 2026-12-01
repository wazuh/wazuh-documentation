.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The following sections cover how to configure the Amazon ALB service to integrate with Wazuh.

Amazon ALB
==========

`Application Load Balancers <https://docs.aws.amazon.com/elasticloadbalancing/latest/application/introduction.html>`__ (Amazon ALB) route HTTP and HTTPS requests to targets. Their access logs record each request, its status code, and the client that sent it.

AWS configuration
-----------------

The following sections cover how to configure the Amazon ALB service to integrate with Wazuh.

Amazon ALB configuration
^^^^^^^^^^^^^^^^^^^^^^^^

#. Go to `S3 buckets <https://s3.console.aws.amazon.com/>`__, copy the name of an existing S3 bucket or :doc:`create a new one </cloud-security/amazon/services/prerequisites/S3-bucket>`. The bucket needs a bucket policy that allows Elastic Load Balancing to write the access logs. The AWS documentation in the note below gives the policy to use.

#. On your AWS console, search for ``ec2`` in the search bar or go to **Services** > **Compute** > **EC2**.

   .. thumbnail:: /images/cloud-security/aws/elastic-load-balancers/alb/01-search-for-ec2.png
      :title: Search for EC2 in the AWS console
      :alt: Search for EC2 in the AWS console
      :align: center
      :width: 80%

#. Go to **Load Balancing** > **Load Balancers** on the left menu. Create a new load balancer or select one or more load balancers and select **Edit load balancer attributes** on the **Actions** menu.

   .. thumbnail:: /images/cloud-security/aws/elastic-load-balancers/alb/02-edit-load-balancer-attributes.png
      :title: Edit load balancer attributes
      :alt: Edit load balancer attributes
      :align: center
      :width: 80%

#. In the **Monitoring** tab, enable **Access logs** and define the S3 bucket and the path where the logs are stored. The Wazuh configuration below uses ``ALB`` as the path. If you enter a different path, set the ``<path>`` value to match it.

   .. thumbnail:: /images/cloud-security/aws/elastic-load-balancers/alb/03-enable-access-logs.png
      :title: Enable ALB access logs
      :alt: Enable ALB access logs
      :align: center
      :width: 80%

   .. note::

      To enable access logs and add the bucket policy that Elastic Load Balancing needs, see `Access logs for your Application Load Balancer <https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-access-logs.html>`__.

.. _alb_policy_configuration:

Policy configuration
^^^^^^^^^^^^^^^^^^^^

Follow the :ref:`creating an AWS policy <creating_an_AWS_policy>` guide to create a policy using the Amazon Web Services console.

To allow an AWS user to use the Wazuh module for AWS with read-only permissions, the user must have a policy like the following attached:

.. code-block:: json
   :emphasize-lines: 12,13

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
           }
       ]
   }

To delete the log files after Wazuh collects them, use the following policy instead:

.. code-block:: json
   :emphasize-lines: 13,14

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
           }
       ]
   }

.. note::

   ``<WAZUH_AWS_BUCKET>`` is a placeholder. Replace it with the actual name of the bucket from which you want to retrieve logs.

Wazuh deletes the log files from the bucket only if you set ``remove_from_bucket`` to ``yes`` in the bucket configuration. This option is off by default and isn't in the sample configuration. You need the second policy only if you turn it on.

.. include:: /_templates/cloud/amazon/attach_policy.rst

Configure Wazuh to process Amazon ALB logs
------------------------------------------

#. Make sure that the AWS integrations are enabled on the Wazuh dashboard, as described in :doc:`Enable AWS integration on the Wazuh dashboard </cloud-security/amazon/services/prerequisites/enabling-integration>`.
#. Add the following :doc:`Wazuh module for AWS </user-manual/reference/ossec-conf/wodle-s3>` configuration to the ``/var/ossec/etc/ossec.conf`` file on the Wazuh agent. Replace ``<WAZUH_AWS_BUCKET>`` with the name of the S3 bucket that stores the ALB access logs. If the file already has a ``<wodle name="aws-s3">`` block, add only the ``<bucket>`` section to it:

   .. code-block:: xml
      :emphasize-lines: 7

      <wodle name="aws-s3">
        <disabled>no</disabled>
        <interval>10m</interval>
        <run_on_start>yes</run_on_start>
        <skip_on_error>yes</skip_on_error>
        <bucket type="alb">
          <name><WAZUH_AWS_BUCKET></name>
          <path>ALB</path>
          <aws_profile>default</aws_profile>
        </bucket>
      </wodle>

   .. note::

      This example uses the ``aws_profile`` authentication parameter. Check the :doc:`Configure AWS credentials </cloud-security/amazon/services/prerequisites/credentials>` section to learn more about the different authentication options and how to use them.

#. Save the changes and restart the Wazuh agent service to apply the changes:

   .. code-block:: console

      # systemctl restart wazuh-agent

ALB use case
------------

Monitoring denied and failed requests
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh raises the AWS load balancer request denied finding when the Application Load Balancer returns HTTP ``403``. For example, a listener rule or AWS WAF returns ``403`` when it denies a request. A server error, such as ``503`` when no healthy target is available, raises the AWS Application Load Balancer server error finding. To see these findings, go to **Amazon Web Services** > **Findings**.

.. thumbnail:: /images/cloud-security/aws/elastic-load-balancers/alb/1-monitoring-denied-and-failed-requests.png
   :title: ALB denied and failed request findings
   :alt: ALB denied and failed request findings
   :align: center
   :width: 80%

Expand a finding to see its details:

-  HTTP status code (``http.response.status_code``)
-  Request method and path (``http.request.method`` and ``url.path``)
-  Full request URL (``url.original``)
-  Client address and port (``source.address`` and ``source.port``)
-  Load balancer (``observer.name``)
-  User agent (``user_agent.original``)
-  Request trace ID (``trace.id``)

.. thumbnail:: /images/cloud-security/aws/elastic-load-balancers/alb/2-monitoring-denied-and-failed-requests.png
   :title: ALB finding details
   :alt: ALB finding details
   :align: center
   :width: 80%
