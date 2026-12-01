.. Copyright (C) 2022 Wazuh, Inc.

.. meta::
   :description: Learn how to configure the Amazon ALB, CLB, and NLB Elastic Load Balancer services to integrate with Wazuh.

Elastic Load Balancers
======================

Wazuh collects the access logs that Elastic Load Balancing stores in an Amazon S3 bucket. You can review denied requests and server errors from Application Load Balancers, backend errors from Classic Load Balancers, and TLS connections from Network Load Balancers. Configure each load balancer type as follows:

.. toctree::
   :titlesonly:

   Amazon Application Load Balancer (ALB)<alb>
   Amazon Classic Load Balancer (CLB)<clb>
   Amazon Network Load Balancer (NLB)<nlb>
