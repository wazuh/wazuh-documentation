.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh AI Analyst writes a weekly report on your Wazuh Cloud environment. Learn how to enable it, download the reports, and what they contain.

AI Analyst
==========

The Wazuh AI Analyst writes a weekly report on your Wazuh Cloud environment. It sums up your security posture and recommends how to fix the threats it found.

AI reports are for paid environments. A trial gets them once you buy it.

Enabling and disabling AI reports
---------------------------------

AI reports are on by default. You need the **Editor** role to turn them off or on.

To turn them off:

#. Open the environment.

#. Select **Manage** > **Disable AI Report**.

Your existing reports stay available.

To turn them on again, select **Manage** > **Enable AI Report**. The next report can take up to a week.

Finding and downloading reports
-------------------------------

The **AI Reports** card on the details page lists the five latest reports.

Select the download icon to get a report as a PDF. Select **See more** to see all reports.

If there are no reports yet, or AI reports are off, the card shows a message instead.

.. thumbnail:: /images/cloud-service/ai-reports-card.jpg
   :title: AI Reports card
   :alt: AI Reports card of the environment details page, which shows Not available when there are no reports.
   :align: center
   :width: 80%

AI Analyst email
----------------

When a report is ready, members who subscribed to AI report notifications get an email with the report attached as a PDF. To choose your notifications, see :doc:`User settings </cloud-service/account-billing/user-settings>`.

The email also shows charts of your protected endpoints, alerts, and active vulnerabilities, and a short summary.

AI report content
-----------------

The report has four sections:

Overall assessment
^^^^^^^^^^^^^^^^^^

A summary of the security posture of your organization during the reporting period.

Alert analysis
^^^^^^^^^^^^^^

Your alerts grouped by MITRE ATT&CK technique and alert level, with recommended actions.

Vulnerability analysis
^^^^^^^^^^^^^^^^^^^^^^

The software vulnerabilities found on your endpoints.

Endpoint analysis
^^^^^^^^^^^^^^^^^

The ten endpoints with the most alerts.

Data privacy and security FAQ
-----------------------------

Is data from Wazuh Cloud environments shared with third parties?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No. Your data is processed by Amazon Bedrock and Anthropic's Claude model only within the AI pipeline and isn't shared beyond that scope. Both providers follow strict data protection policies that prevent sharing customer data with external parties.

Is data used to train AI models?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No. Customer data isn't used for model training or improvement, as stated in Anthropic's terms of service under Amazon Bedrock. Your data is used only to generate your security analysis reports and isn't retained or used for any other purpose.

Can data leak to third parties?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The service uses several layers of security to prevent data leaks. Data transmission is encrypted, and Amazon Bedrock applies enterprise-grade security controls. Claude runs in isolated processing environments, with no permanent data storage during processing. Access is restricted to authorized Wazuh service components.

How do I use the recommendations in the AI report?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Treat AI-generated recommendations as advisory. You are responsible for reviewing and validating all AI-generated recommendations, and for acting according to your internal security policies and risk assessments. Consult security professionals when necessary.

The service is subject to the limitations and disclaimers in the `AWS service terms (Section 50) <https://aws.amazon.com/service-terms/>`__ and `Anthropic's commercial terms of service <https://assets.claude.com/6b68a6508f0210c5fe08f0199caa05c4ee6fb4dc.pdf>`__.

Service operations FAQ
----------------------

How often are reports generated?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Once a week, while AI reports are enabled for the environment.

Can I customize the analysis parameters?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No. The service uses predefined parameters.

What happens if the AI service is unavailable?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Report generation pauses during the outage and resumes automatically when the service is restored.

What data is included in the analysis?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The analysis includes security alerts and their MITRE ATT&CK mappings, vulnerability detection results, and high-priority rule matches. It also includes endpoint activity patterns and operating system and package vulnerability data.

Can I opt out of the AI Analyst?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Yes. Open the environment and select **Manage** > **Disable AI Report**.
