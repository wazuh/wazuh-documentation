.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn the steps to clean up your Wazuh Kubernetes deployment, including deleting the Wazuh agent examples, workloads, the Traefik ingress controller, and persistent volumes.

Cleaning up a Wazuh Kubernetes deployment
=========================================

When you no longer need your Wazuh Kubernetes deployment, or you want a fresh deployment, remove all its resources. Otherwise, orphaned configurations and volumes keep consuming cluster resources.

This section deletes the Wazuh workloads, Services, Secrets, network policies, and persistent volumes. It also deletes the Traefik ingress controller and the Wazuh agent examples. Run every command from the root of the ``wazuh-kubernetes`` repository.

#. Remove the Wazuh agent deployment (if you deployed the example).

   .. code-block:: console

      $ kubectl delete namespace wazuh-daemonset wazuh-sidecar

   Then remove ``/var/lib/wazuh`` on each node where you deployed a DaemonSet agent. On Minikube, run the following command:

   .. code-block:: console

      $ minikube ssh -- sudo rm -rf /var/lib/wazuh

   On other clusters, such as Amazon EKS, run the following command for each node. Get the node names with ``kubectl get nodes``. You can skip this step if you delete the nodes.

   .. code-block:: console

      $ kubectl debug node/<NODE_NAME> --profile=sysadmin --image=busybox:1.36 -- rm -rf /host/var/lib/wazuh

   The command creates a debug pod in your current namespace. Delete it with ``kubectl delete pod <DEBUG_POD_NAME>``.

#. Remove the Wazuh deployment.

   To delete the Wazuh deployment, run the following command from the repository directory.

   .. tabs::

      .. group-tab:: EKS cluster

         .. code-block:: console

            $ kubectl delete -k envs/eks/

      .. group-tab:: Local cluster

         .. code-block:: console

            $ kubectl delete -k envs/local-env/

   This command removes every resource defined in the ``kustomization.yml`` file.

   .. note::

      Deleting the wazuh namespace can race ahead of the individual resource deletes it triggers, occasionally printing ``Error from server (NotFound)`` for a resource that has been deleted. This is expected and does not indicate a failed cleanup.

#. Run the following command from your repository directory to delete the Traefik ingress controller (EKS cluster).

   .. code-block:: console

      $ kubectl delete -k traefik/runtime/
      $ kubectl delete -f traefik/crd/kubernetes-crd-definition-v1.yml

   On a local cluster, only the Traefik CRDs were applied. Delete them with the following command:

   .. code-block:: console

      $ kubectl delete -f traefik/crd/

#. Run the command below to check if any persistent volumes remain after deleting the cluster.

   .. code-block:: console

      $ kubectl get persistentvolume

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      NAME                                       CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS     CLAIM                                               STORAGECLASS    VOLUMEATTRIBUTESCLASS   REASON   AGE
      pvc-fb821971-f7c4-11e8-b9b8-022ada63b4ac   20Gi       RWO            Retain           Released   wazuh/wazuh-manager-master-wazuh-manager-master-0   wazuh-volumes   <unset>                          4m26s
      pvc-024466da-f7c5-11e8-b9b8-022ada63b4ac   20Gi       RWO            Retain           Released   wazuh/wazuh-manager-worker-wazuh-manager-worker-1   wazuh-volumes   <unset>                          4m26s
      pvc-5d1e7a2c-f7c4-11e8-b9b8-022ada63b4ac   50Gi       RWO            Retain           Released   wazuh/wazuh-indexer-wazuh-indexer-1                 wazuh-volumes   <unset>                          4m26s
      pvc-6e2f8b3d-f7c4-11e8-b9b8-022ada63b4ac   50Gi       RWO            Retain           Released   wazuh/wazuh-indexer-wazuh-indexer-2                 wazuh-volumes   <unset>                          4m26s
      pvc-ffe7bf66-f7c4-11e8-b9b8-022ada63b4ac   20Gi       RWO            Retain           Released   wazuh/wazuh-manager-worker-wazuh-manager-worker-0   wazuh-volumes   <unset>                          4m26s
      pvc-7f309c4e-f7c4-11e8-b9b8-022ada63b4ac   1Gi        RWO            Retain           Released   wazuh/wazuh-dashboard-config                        wazuh-volumes   <unset>                          4m26s
      pvc-b3226ad3-f7c4-11e8-b9b8-022ada63b4ac   50Gi       RWO            Retain           Released   wazuh/wazuh-indexer-wazuh-indexer-0                 wazuh-volumes   <unset>                          4m26s

   On EKS, the ``wazuh-volumes`` class uses the Retain reclaim policy. The volumes move to the Released state and keep their data until you delete them.

   On a local cluster, the ``wazuh-volumes`` class uses the default Delete reclaim policy, which is intended to remove volumes automatically. However, this behavior depends on the storage provisioner.

   .. note::

      A volume still bound to a claim cannot be deleted. Delete the claim or its namespace first. The "Remove the Wazuh deployment" step above already does this for a full cleanup.

   Run the command below to explicitly delete the volumes.

   .. code-block:: console

      $ kubectl delete persistentvolume <PV_NAME>

   Replace ``<PV_NAME>`` with the name of the persistent volume, for example, ``pvc-b3226ad3-f7c4-11e8-b9b8-022ada63b4ac``.

   Repeat the ``kubectl delete`` command to delete all Wazuh-related persistent volumes.

   On Amazon EKS, deleting a persistent volume with the Retain policy doesn't delete its EBS volume. The EBS volume stays in AWS with the Wazuh data on it, and AWS keeps billing it. If you no longer need the data, change the reclaim policy of each persistent volume to ``Delete``. Kubernetes then deletes the persistent volume and its EBS volume. Check that the persistent volume is gone. If it's still listed, delete it with ``kubectl delete persistentvolume <PV_NAME>``:

   .. code-block:: console
      :emphasize-lines: 1

      $ kubectl patch pv <PV_NAME> -p '{"spec":{"persistentVolumeReclaimPolicy":"Delete"}}'
      $ kubectl get persistentvolume

   If you already deleted the persistent volumes, delete their EBS volumes in AWS. To find the EBS volume IDs, run the following command before you delete the persistent volumes:

   .. code-block:: console

      $ kubectl get persistentvolume -o custom-columns=PV:.metadata.name,EBS:.spec.awsElasticBlockStore.volumeID,CSI:.spec.csi.volumeHandle

   Then delete each EBS volume with the following command, or from the Amazon EC2 console under **Elastic Block Store** > **Volumes**:

   .. code-block:: console

      $ aws ec2 delete-volume --region <REGION> --volume-id <VOLUME_ID>

   Stop the port-forwards, remove the local files, and restore the repository files that the deployment edited. Keep ``wazuh/wazuh-ca/`` if you plan to redeploy with the same CA. In that case, skip the ``sudo rm -rf wazuh/wazuh-ca`` command. These local files hold the passwords, the cluster key, and the private keys in clear text, so delete them unless you plan to restore the volumes. ``wazuh/wazuh-ca/`` is owned by ``root`` with mode ``0700``, so removing it needs ``sudo``.

   .. code-block:: console

      $ pkill -f 'kubectl -n wazuh port-forward'
      $ sudo rm -rf wazuh/config/credentials wazuh/wazuh-certificates wazuh/config/indexer/certs wazuh/config/manager/certs wazuh/config/dashboard/certs wazuh/config/root-ca/certs wazuh/config.yml wazuh/wazuh-certs-tool.sh wazuh/wazuh-certificates-tool.log
      $ sudo rm -rf wazuh/wazuh-ca
      $ git checkout -- envs/local-env/storage-class.yaml wazuh/base/ingressRoute-tcp-dashboard.yaml

   Also delete the Wazuh agent manifests you created in :ref:`Wazuh agent deployment on Kubernetes <kubernetes-wazuh-agent-deployment>`. They hold the enrollment token in clear text. Run this command in the directory where you created them:

   .. code-block:: console

      $ rm -f wazuh-agent-daemonset.yaml wazuh-agent-sidecar.yaml allow-agents-to-manager-np.yaml

   If you created a Minikube cluster only for this deployment, remove it with its images and volumes:

   .. code-block:: console

      $ minikube delete

   If you pre-loaded the Wazuh images, also remove them from the Docker host:

   .. code-block:: console

      $ docker rmi wazuh/wazuh-indexer:|WAZUH_CURRENT_KUBERNETES_TAG| wazuh/wazuh-manager:|WAZUH_CURRENT_KUBERNETES_TAG| wazuh/wazuh-dashboard:|WAZUH_CURRENT_KUBERNETES_TAG|
