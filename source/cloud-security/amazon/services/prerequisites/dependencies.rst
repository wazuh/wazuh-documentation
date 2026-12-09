.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Integrating AWS services with the Wazuh agent requires certain dependencies to be installed on the agent.

Installing dependencies
=======================

.. |service| replace:: AWS

.. include:: /_templates/cloud/notes.rst

We outline the dependencies needed to configure the integration on a Wazuh agent installed on a Linux endpoint.

Python
------

.. |py_cloud_cont_min| replace:: |PYTHON_CLOUD_CONTAINERS_MIN|
.. |py_cloud_cont_max| replace:: |PYTHON_CLOUD_CONTAINERS_MAX|

.. include:: /_templates/cloud/python_installation.rst

.. note::

   On Amazon Linux 2, the ``python3`` package can install Python 3.7, which is not supported by the Wazuh module for AWS. Install Python 3.8 and its pip package instead:

   .. code-block:: console

      # amazon-linux-extras enable python3.8 && yum install python38 python38-pip

   Change the first line of the AWS module script so the module uses the same interpreter as its dependencies:

   .. code-block:: console

      # sed -i '1s|^#!/usr/bin/env python3$|#!/usr/bin/env python3.8|' /var/ossec/wodles/aws/aws-s3

   Use ``pip3.8`` wherever the instructions below use ``pip3``. After installing the dependencies, restart the Wazuh agent to apply the interpreter change.

.. |module_script| replace:: ``/var/ossec/wodles/aws/aws-s3``

.. include:: /_templates/cloud/pip_installation.rst

.. _boto-3:

AWS client library for Python
-----------------------------

`Boto3 <https://boto3.readthedocs.io/>`__ is the official package supported by Amazon to manage AWS resources. It is used to download log messages from the different AWS services supported by Wazuh. The Wazuh module for AWS is tested with ``boto3`` version ``1.34.135``, the version used in the commands below. Other ``boto3`` releases should maintain compatibility although we cannot assure it.

Execute the following command to install the dependencies:

.. tabs::

   .. group-tab:: Python 3.8

      NumPy 1.26.0 requires Python 3.9 or later. Use NumPy 1.24.4 with Python 3.8.

      .. code-block:: console

         # pip3 install boto3==1.34.135 pyarrow==14.0.1 numpy==1.24.4

   .. group-tab:: Python 3.9–3.10

      .. code-block:: console

         # pip3 install boto3==1.34.135 pyarrow==14.0.1 numpy==1.26.0

   .. group-tab:: Python 3.11–3.12

      .. code-block:: console

         # pip3 install --break-system-packages boto3==1.34.135 pyarrow==14.0.1 numpy==1.26.0

      .. note::

         If you're using a virtual environment, remove the ``--break-system-packages`` parameter from the command above.

   .. group-tab:: Python 3.13

      .. code-block:: console

         # pip3 install --break-system-packages "numpy==2.1.0" "pyarrow==18.0.0" "boto3==1.34.135"

      .. note::

         If you're using a virtual environment, remove the ``--break-system-packages`` parameter from the command above.
