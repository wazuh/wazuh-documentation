.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Edit your personal details, change your password, set up multi-factor authentication, and choose your notifications in Wazuh Console.

User settings
=============

Your user settings apply in every organization you belong to.

#. In the header, open the account menu.

#. Select **User Settings**.

Personal Details
----------------

The **Personal Details** tab shows your profile. All fields are required. Wazuh Console sends emails to your **Notifications email**, and organization invitations must go to that address.

#. Select the **Personal Details** tab.

#. Change the fields.

#. Select **Save changes**.

   .. note::

      The email address you use to sign in can't be changed. You can change the **Notifications email** to receive emails at a different address.

Changing **Company** doesn't rename your organization.

Password and Security
---------------------

Changing your password
^^^^^^^^^^^^^^^^^^^^^^

#. Select the **Password and Security** tab.

#. Enter your **Current password**.

#. Enter the **New password** twice. It must have 12 to 72 characters.

#. Select **Update password**.

   .. thumbnail:: /images/cloud-service/password-and-security-tab.png
      :title: Password and Security tab
      :alt: Password and Security tab of the user settings with the password form and the Set up MFA button.
      :align: center
      :width: 80%

If you forgot it, select **Forgot password?** to get a reset link by email. See :ref:`Resetting a forgotten password <cloud_create_account_resetting_a_forgotten_password>`.

Setting up multi-factor authentication
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

With multi-factor authentication (MFA), you also enter a six-digit code from an authenticator app when you log in.

#. Select the **Password and Security** tab.

#. Select **Set up MFA**.

#. Scan the QR code with your authenticator app. If you can't, select **Can't scan the QR code?** and enter the key.

#. Select **Continue**.

#. Enter the six-digit **Verification code** from the app.

#. Select **Continue**.

#. Copy the recovery code and keep it somewhere safe.

   .. warning::

      Wazuh Console doesn't show this code again. Copy it before you continue.

#. Select **I have saved my recovery code**.

From now on, Wazuh Console asks for a code when you log in.

Using the recovery code
^^^^^^^^^^^^^^^^^^^^^^^

If you can't use your authenticator app, enter the recovery code instead of the verification code. It works once, so generate a new one right after.

Generating a new recovery code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Do this after you use your code, or if someone else might know it. The old code stops working.

#. Select the **Password and Security** tab.

#. Select **Generate new recovery code**, then **Generate new code**.

#. Select the eye icon to show the code, and keep it somewhere safe.

#. Select **Ready**. The code isn't shown again.

Disabling multi-factor authentication
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

We don't recommend turning MFA off.

#. Select the **Password and Security** tab.

#. Select **Disable MFA**, then **Disable MFA** again to confirm.

You can set it up again at any time.

If you lose both your authenticator app and your recovery code, contact Wazuh. See :doc:`Support </cloud-service/support>`.

Notifications
-------------

The **Notifications** tab lists the notifications you received. Unread ones are highlighted.

The bell icon in the header shows the latest ones.

Notification Settings
---------------------

Choose how you get each type of notification.

#. Select the **Notification Settings** tab.

#. Expand a notification type.

#. Turn **Notification bell** or **Email** on or off.

   .. thumbnail:: /images/cloud-service/notification-settings-tab.png
      :title: Notification Settings tab
      :alt: Notification Settings tab of the user settings with the list of notification types.
      :align: center
      :width: 80%

Changes save right away. Some notifications are required and can't be turned off.
