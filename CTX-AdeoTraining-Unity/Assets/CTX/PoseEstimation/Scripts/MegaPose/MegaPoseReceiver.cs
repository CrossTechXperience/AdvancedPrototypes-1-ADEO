using System;
using System.Collections.Generic;
using PassthroughCameraSamples.MultiObjectDetection;
using UnityEngine;

namespace PassthroughCameraSamples.MegaPose
{
    /// <summary>
    /// Serializable data structure for 3D position data
    /// </summary>
    [System.Serializable]
    public class Vector3Data
    {
        public float x, y, z;

        public Vector3 ToUnityVector3() => new Vector3(x, y, z);
    }

    /// <summary>
    /// Serializable data structure for quaternion rotation data
    /// </summary>
    [System.Serializable]
    public class QuaternionData
    {
        public float x, y, z, w;

        public Quaternion ToUnityQuaternion() => new Quaternion(x, y, z, w);
    }

    /// <summary>
    /// Represents a 6DOF pose with position, rotation, and confidence
    /// </summary>
    [System.Serializable]
    public class Pose6DOF
    {
        public string label;
        public Vector3Data position;
        public QuaternionData rotation;
        public float confidence;
    }

    /// <summary>
    /// Response structure for MegaPose TCP data
    /// </summary>
    [System.Serializable]
    public class MegaPoseResponse
    {
        public List<Pose6DOF> poses_6dof;
    }

    /// <summary>
    /// Handles MegaPose data reception and visualization of 6DOF poses
    /// </summary>
    public class MegaPoseReceiver : MonoBehaviour
    {
        [Header("Object Visualization")]
        [SerializeField] private GameObject defaultObjectPrefab;
        [SerializeField] private bool visualizePoses = true;
        [SerializeField] private float objectScale = 1.0f;

        [Header("Burst Settings")]
        [SerializeField] private OVRInput.RawButton clearButton = OVRInput.RawButton.X;

        // Private fields
        private TCPServer tcpSender;
        private readonly Dictionary<string, GameObject> objectPrefabs = new Dictionary<string, GameObject>();
        private readonly Dictionary<string, GameObject> currentVisualizedObjects = new Dictionary<string, GameObject>();
        private readonly Dictionary<string, Pose6DOF> latestPoses = new Dictionary<string, Pose6DOF>();

        // Events
        public System.Action<List<Pose6DOF>> OnPosesReceived;

        #region Unity Lifecycle
        void Start()
        {
            InitializeTCPConnection();
        }

        void Update()
        {
            HandleInput();
        }
        #endregion

        #region Initialization
        private void InitializeTCPConnection()
        {
            tcpSender = GetComponent<TCPServer>() ?? FindAnyObjectByType<TCPServer>();
        }
        #endregion

        #region Input Handling
        private void HandleInput()
        {
            // Clear objects with controller X button (by default)
            if (OVRInput.GetUp(clearButton))
            {
                ClearAllVisualizedObjects();
            }
        }
        #endregion

        #region Data Processing
        /// <summary>
        /// Processes incoming MegaPose JSON response and updates visualizations
        /// </summary>
        /// <param name="jsonResponse">JSON string containing MegaPose data</param>
        public void ProcessMegaPoseResponse(string jsonResponse)
        {
            if (string.IsNullOrEmpty(jsonResponse))
            {
                return;
            }

            try
            {
                var response = JsonUtility.FromJson<MegaPoseResponse>(jsonResponse);

                if (response?.poses_6dof == null)
                {
                    return;
                }

                if (visualizePoses)
                {
                    VisualizePoses(response.poses_6dof);
                }

                OnPosesReceived?.Invoke(response.poses_6dof);
            }
            catch (Exception e)
            {
                Debug.LogError($"Error parsing MegaPose response: {e.Message}");
            }
        }
        #endregion

        #region Pose Visualization
        /// <summary>
        /// Visualizes the received poses by creating or updating GameObjects
        /// </summary>
        private void VisualizePoses(List<Pose6DOF> poses)
        {
            var updatedObjects = new HashSet<string>();

            foreach (var pose in poses)
            {
                if (pose?.position == null || pose.rotation == null) continue;

                string objectId = GenerateObjectId(pose);
                updatedObjects.Add(objectId);

                var obj = GetOrCreatePoseObject(objectId, pose);
                if (obj != null)
                {
                    UpdateObjectPose(obj, pose);
                }
            }
        }

        /// <summary>
        /// Generates a unique object ID based on pose data
        /// </summary>
        private string GenerateObjectId(Pose6DOF pose)
        {
            return $"{pose.label}_{pose.position.x:F2}_{pose.position.y:F2}_{pose.position.z:F2}";
        }

        /// <summary>
        /// Gets existing object or creates a new one for the given pose
        /// </summary>
        private GameObject GetOrCreatePoseObject(string objectId, Pose6DOF pose)
        {
            // Check if object already exists
            if (currentVisualizedObjects.TryGetValue(objectId, out GameObject existingObj) && existingObj != null)
            {
                return existingObj;
            }

            // Create new object
            var newObj = CreatePoseObject(pose);
            if (newObj != null)
            {
                currentVisualizedObjects[objectId] = newObj;
            }

            return newObj;
        }

        /// <summary>
        /// Creates a new GameObject to represent the given pose
        /// </summary>
        private GameObject CreatePoseObject(Pose6DOF pose)
        {
            var prefab = GetPrefabForLabel(pose.label);
            if (prefab == null)
            {
                return null;
            }

            var obj = Instantiate(prefab);
            obj.name = $"MegaPose_{pose.label}_{pose.confidence:F2}";

            ConfigurePoseObject(obj, pose);
            return obj;
        }

        /// <summary>
        /// Gets the appropriate prefab for the given label
        /// </summary>
        private GameObject GetPrefabForLabel(string label)
        {
            return objectPrefabs.TryGetValue(label, out GameObject specificPrefab) ? specificPrefab : defaultObjectPrefab;
        }

        /// <summary>
        /// Configures a pose object with proper scale and material
        /// </summary>
        private void ConfigurePoseObject(GameObject obj, Pose6DOF pose)
        {
            UpdateObjectPose(obj, pose);
            obj.transform.localScale = Vector3.one * objectScale;
        }

        /// <summary>
        /// Updates the position and rotation of an object based on pose data
        /// </summary>
        private void UpdateObjectPose(GameObject obj, Pose6DOF pose)
        {
            if (obj == null || pose?.position == null || pose.rotation == null) return;

            obj.transform.position = pose.position.ToUnityVector3();
            obj.transform.rotation = pose.rotation.ToUnityQuaternion();
        }
        #endregion

        #region Public API

        /// <summary>
        /// Clears all currently visualized objects
        /// </summary>
        public void ClearAllVisualizedObjects()
        {
            foreach (var obj in currentVisualizedObjects.Values)
            {
                if (obj != null)
                {
                    Destroy(obj);
                }
            }
            
            currentVisualizedObjects.Clear();
        }
        #endregion
    }
}