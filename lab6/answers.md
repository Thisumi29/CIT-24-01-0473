# Lab 6 – Checkpoint Answers

## Q1
The control plane makes cluster-wide decisions (scheduling pods, storing cluster state in etcd, watching desired vs actual state, exposing the API).Worker nodes are where application containers actually run, managed locally by kubelet and kube-proxy.

## Q2
Yes, the IP changed after delete + recreate. Pods are "ephemeral" — deleting one destroys it permanently, and Kubernetes assigns a brand new Pod (with a new IP) when it's recreated, even from the same manifest.

## Q3
When I deleted the pod, the Deployment's controller detected that actual replica count no longer matched the desired count (3). This gap triggered the control loop to create a replacement Pod, reconciling actual state back to desired state — this is self-healing.

## Q4
Because each tier (frontend, api, cache, database) is a separate Deployment with its own label selector, scaling one Deployment's replica count only affects Pods matching that Deployment's selector — it has no effect on the other tiers.

## Q5
Port-forward creates a temporary local tunnel to ONE specific Pod — if that pod dies, the tunnel breaks. A Service is a stable, permanent virtual IP/DNS name that load-balances traffic across all matching Pods, so it keeps working even when individual Pods are replaced and get new IPs.

## Q6
Docker Compose has no built-in rolling update or rollback mechanism — updating usually means manually stopping/recreating containers with downtime, and reverting means manually remembering the old image tag. Kubernetes Deployments track revision history and can update/rollback with
a single command and zero downtime.

## Q7
Frontend and API are stateless — any replica is interchangeable and doesn'tneed a stable identity or storage, so a Deployment (random pod names, no
ordering) works fine. The database is stateful — it needs a stable name(postgres-0), stable per-pod storage that survives restarts, and ordered
startup/shutdown, which only a StatefulSet with a PersistentVolumeClaimprovides.

## Q8
No. A plain Deployment without a PersistentVolumeClaim would lose the data when the Pod was deleted, since storage would be tied to the Pod's own
lifecycle. The PVC decouples storage from the Pod, so a replacement Pod reattaches to the same volume and the data survives.

## Q9
The status shown was ImagePullBackOff / ErrImagePull — not one of the four statuses in the lecture table (Running/Pending/CrashLoopBackOff/OOMKilled).
It means the Pod was successfully scheduled onto a node, but the container runtime couldn't pull the specified image tag (because it doesn't exist),
so Kubernetes keeps retrying the pull with an increasing backoff instead of ever starting the container.