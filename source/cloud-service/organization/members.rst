.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Invite members to your organization in Wazuh Console, manage pending invitations, and accept an invitation.

Members and invitations
=======================

Roles
-----

Each member is an **Editor** or a **Viewer**. For what each role can do, see :ref:`Roles under Getting started <cloud_console_overview_roles>`.

The person who creates the organization is its first editor. Invited members get the role chosen in their invitation.

Viewing members
---------------

#. In the sidebar, select **Organization**.

#. Select the **Members** tab.

The tab lists each member with their role and join date.

Inviting a member
-----------------

You need the **Editor** role.

#. In the sidebar, select **Organization**.

#. Select the **Members** tab, then select **Invite member**.

#. Enter the person's **Email**.

#. Select a **Role**. The default is **Viewer**.

#. Select **Create invitation**.

   .. thumbnail:: /images/cloud-service/invite-member-dialog.png
      :title: Invite member dialog
      :alt: Invite member dialog with the Email and Role fields and the Create invitation button.
      :align: center
      :width: 80%

Wazuh Console emails the invitation. It shows in the **Pending Invitations** tab.

Invitations expire after 7 days. You can have only one pending invitation per email address.

Send it to the **Notifications email** of the person's Wazuh Console account, or they can't accept it. See :doc:`User settings </cloud-service/account-billing/user-settings>`.

Managing pending invitations
----------------------------

You need the **Editor** role.

#. In the sidebar, select **Organization**.

#. Select the **Pending Invitations** tab.

   .. thumbnail:: /images/cloud-service/pending-invitations-tab.png
      :title: Pending Invitations tab
      :alt: Pending Invitations tab of the Organization settings page with the Invite member button.
      :align: center
      :width: 80%

The tab lists invitations that aren't accepted yet.

Open the options menu of an invitation to:

+------------+------------------------------------------------------------------------+
| **Action** | **Description**                                                        |
+============+========================================================================+
| **Show**   | Opens **Invitation details**, with the state, email, role, inviter,    |
|            | and the dates on which the invitation was created, sent, and expires.  |
+------------+------------------------------------------------------------------------+
| **Resend** | Sends the invitation again with a fresh link. The invitation expires 7 |
|            | days after it is resent, and the earlier link stops working.           |
+------------+------------------------------------------------------------------------+
| **Cancel** | Cancels the invitation after you confirm. Its link stops working, and  |
|            | the invitation leaves the **Pending Invitations** tab.                 |
+------------+------------------------------------------------------------------------+
| **Delete** | Permanently deletes the invitation after you confirm.                  |
+------------+------------------------------------------------------------------------+

.. _cloud_members_accepting_an_invitation:

Accepting an invitation
-----------------------

When someone invites you, you get an email with a link.

#. Open the invitation link.

#. Log in. If you don't have an account, create one with the invited email address. See :doc:`Creating an account </cloud-service/getting-started/create-account>`.

#. Check the organization, the role, and who invited you.

#. Select **Accept invitation**, or **Not now** to decide later.

Wazuh Console switches to the organization you joined. See :doc:`Organization </cloud-service/organization/index>`.

If the invitation can't be accepted
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-----------------------------------------------------------------------+------------------------------------------------------------------------+
| **Message**                                                           | **What to do**                                                         |
+=======================================================================+========================================================================+
| **Invitation has expired.**                                           | Ask an editor of the organization to resend the invitation.            |
+-----------------------------------------------------------------------+------------------------------------------------------------------------+
| **Invitation is no longer pending.**                                  | The invitation was already accepted or was canceled. Ask an editor of  |
|                                                                       | the organization for a fresh invitation if needed.                     |
+-----------------------------------------------------------------------+------------------------------------------------------------------------+
| **Invitation was not found.**                                         | The link is incomplete or the invitation was deleted. Ask an editor of |
|                                                                       | the organization for a fresh invitation.                               |
+-----------------------------------------------------------------------+------------------------------------------------------------------------+
| **This invitation was sent to <EMAIL>. Sign out and sign in with that | The invitation was sent to a different address than the                |
| account to accept it.**                                               | **Notifications email** of the account you are signed in with. Sign in |
|                                                                       | with the account that uses the invited address, change your            |
|                                                                       | **Notifications email** to the invited address, or ask for an          |
|                                                                       | invitation to your address.                                            |
+-----------------------------------------------------------------------+------------------------------------------------------------------------+
| **Invitation could not be accepted.**                                 | Open the invitation link again. If the problem continues, contact      |
|                                                                       | Wazuh. See |cloud_doc_support|.                                        |
+-----------------------------------------------------------------------+------------------------------------------------------------------------+


.. |cloud_doc_support| replace:: :doc:`Support </cloud-service/support>`
