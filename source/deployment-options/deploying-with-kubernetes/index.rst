.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Deploy Wazuh 5.0 on a Kubernetes cluster you already run, on Amazon EKS or on a local cluster such as Minikube, and deploy Wazuh agents on Kubernetes.

Deployment on Kubernetes
========================

Use this guide to deploy Wazuh 5.0 on a `Kubernetes <https://kubernetes.io/>`__ cluster you already run, on Amazon EKS or on a local cluster such as Minikube. The manifests in the ``wazuh-kubernetes`` repository deploy the Wazuh indexer, the Wazuh dashboard, and a Wazuh manager cluster with master and worker nodes. To run Wazuh in containers on one host, use the Docker deployment instead.

To transition a Wazuh 4.x deployment on Kubernetes to Wazuh 5.x, see :ref:`Kubernetes deployments <migration_kubernetes_deployments>` in the Transitioning from 4.x to 5.x documentation.

.. toctree::
   :maxdepth: 1
   :hidden:

   kubernetes-conf
   kubernetes-deployment
   kubernetes-clean-up
