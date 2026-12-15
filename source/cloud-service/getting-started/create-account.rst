.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Create a Wazuh Console account, confirm your email address, log in, reset a forgotten password, and learn how your organization is created.

Creating an account
===================

Signing up
----------

#. Go to `https://console.cloud.wazuh.com/signup <https://console.cloud.wazuh.com/signup>`__. From the login page, you can also select **Sign up**.

#. Fill in the **Create your account** form.

   You log in with your **Email**. Your organization is named after your **Company**. The **Password** must have 12 to 72 characters.

   .. thumbnail:: /images/cloud-service/create-account-form.png
      :title: Create your account form
      :alt: Wazuh Console sign-up page with the Create your account form and its fields.
      :align: center
      :width: 80%

#. Select **Create account**. By signing up, you accept the `Terms of service <https://wazuh.com/legal-resources/cloud-account-terms-of-use/>`__ and the `Privacy Statement <https://wazuh.com/privacy/>`__.

Wazuh Console sends a confirmation link to your email.

Confirming your email address
-----------------------------

#. Open the email you receive and select the confirmation link.

#. On the **Confirm your email address** page, select **Confirm my email**.

The link is valid for 7 days. If no email arrives, check your spam folder or sign up again.

Logging in
----------

#. Go to `https://console.cloud.wazuh.com/login <https://console.cloud.wazuh.com/login>`__.

#. Enter your **Email** and **Password**.

#. Select **Log in**.

   .. thumbnail:: /images/cloud-service/login-page.png
      :title: Wazuh Console login page
      :alt: Wazuh Console login page with the Email and Password fields and the Log in button.
      :align: center
      :width: 80%

If you use multi-factor authentication, Wazuh Console also asks for a code:

#. On the **Enter your authentication code** page, enter the six-digit **Verification code** from your authenticator app.

#. Select **Continue**.

If you can't use your authenticator app, select **Use recovery code instead** and enter the recovery code you saved. It works only once.

To enable multi-factor authentication, see :doc:`User settings </cloud-service/account-billing/user-settings>`.

Setting up multi-factor authentication again
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If you set up multi-factor authentication in Wazuh Cloud before Wazuh Console was introduced, your password still works, but your old authenticator codes don't. After you log in, Wazuh Console shows **You are signed in** with a warning. Set up multi-factor authentication again:

#. Select **Set up two-factor authentication**. Wazuh Console opens the **Password and Security** tab of your user settings.

#. Follow the steps in :doc:`User settings </cloud-service/account-billing/user-settings>` to register your authenticator app and save your recovery code.

To do it later, select **Continue**.

.. _cloud_create_account_resetting_a_forgotten_password:

Resetting a forgotten password
------------------------------

#. On the login page, select **Forgot your password?**.

#. On the **Reset your password** page, enter your **Email** and select **Send reset instructions**.

#. Open the email you receive and select the reset link.

#. On the **Choose a new password** page, enter your **New password** and **Confirm password**.

#. Select **Reset password**.

The reset link is valid for 1 day. Resetting your password logs you out of every device.

Your organization
-----------------

The first time you log in, Wazuh Console creates an organization named after your company and makes you its **Editor**. Without a company, it uses your name followed by ``personal``, for example ``Jane Doe personal``.

Your organization holds your environments, subscriptions, invoices, and members. To learn about roles, see :ref:`Roles <cloud_console_overview_roles>`. To manage your organization, see :doc:`Organization </cloud-service/organization/index>`.

Accepting an invitation
-----------------------

When someone invites you to their organization, you get an email with a link. To accept it, see :ref:`Accepting an invitation under Organization <cloud_members_accepting_an_invitation>`.
