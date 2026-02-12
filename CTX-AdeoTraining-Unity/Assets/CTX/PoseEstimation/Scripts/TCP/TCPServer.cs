using System;
using System.Collections;
using System.Collections.Generic;
using System.Net.Sockets;
using System.Threading.Tasks;
using UnityEngine;
using System.Text;

using PassthroughCameraSamples.MegaPose;

namespace PassthroughCameraSamples.MultiObjectDetection
{
    /// <summary>
    /// Camera data for MegaPose processing
    /// </summary>
    [System.Serializable]
    public class CameraData
    {
        public Vector3 position;
        public Vector3 rotation;
        public Vector3 forward;
        public Vector3 right;
        public Vector3 up;
        public float fieldOfView;
        public float nearClipPlane;
        public float farClipPlane;
        public Vector3 passthroughPosition;
        public Quaternion passthroughRotation;
        public float[] intrinsicMatrix;
        public float aspectRatio;
        public int imageWidth;
        public int imageHeight;
    }

    /// <summary>
    /// 2D bounding box detection data
    /// </summary>
    [System.Serializable]
    public class BoundingBox
    {
        public float x1, y1, x2, y2;
        public float confidence;
        public int classId;
        public string className;
    }

    /// <summary>
    /// Frame data sent to MegaPose server
    /// </summary>
    [System.Serializable]
    public class FrameData
    {
        public CameraData cameraData;
        public List<BoundingBox> boundingBoxes;
        public long timestamp;
    }

    /// <summary>
    /// Simplified TCP communication for MegaPose server
    /// </summary>
    public class TCPServer : MonoBehaviour
    {
        [Header("TCP Configuration")]
        [SerializeField] private string serverIP = "192.168.50.10";
        [SerializeField] private int serverPort = 8888;
        [SerializeField] private bool autoConnect = true;

        [Header("Frame Settings")]
        [SerializeField] private int maxImageWidth = 640;
        [SerializeField] private int maxImageHeight = 640;
        [SerializeField] private int jpegQuality = 75;

        [Header("Input")]
        [SerializeField] private OVRInput.RawButton sendButton = OVRInput.RawButton.B;

        [Header("VR Camera")]
        [SerializeField] public PassthroughCameraEye Eye = PassthroughCameraEye.Right;

        // Core components
        private TcpClient tcpClient;
        private NetworkStream stream;
        private Camera vrCamera;
        private MegaPoseReceiver megaPoseReceiver;

        // State
        public bool isConnected = false;
        private bool isSending = false;

        // Current frame data
        private readonly List<BoundingBox> currentBoundingBoxes = new List<BoundingBox>();
        private string[] labels;
        private Texture lastFrameTexture;

        #region Unity Lifecycle
        void Start()
        {
            megaPoseReceiver = GetComponent<MegaPoseReceiver>();
            if (autoConnect) ConnectToServer();
        }

        void Update()
        {
            if (OVRInput.GetUp(sendButton) && isConnected && !isSending)
            {
                SendCurrentFrame();
            }
        }

        void OnDestroy() => Disconnect();
        #endregion

        #region Public API
        /// <summary>
        /// Connect to MegaPose TCP server
        /// </summary>
        public async void ConnectToServer()
        {
            if (isConnected) return;

            try
            {
                tcpClient = new TcpClient();
                await tcpClient.ConnectAsync(serverIP, serverPort);
                stream = tcpClient.GetStream();
                isConnected = true;
                Debug.Log($"Connected to MegaPose server at {serverIP}:{serverPort}");
                StartCoroutine(ReceiveResponsesCoroutine());
            }
            catch (Exception e)
            {
                Debug.LogError($"Connection failed: {e.Message}");
                isConnected = false;
            }
        }

        /// <summary>
        /// Disconnect from server
        /// </summary>
        public void Disconnect()
        {
            isConnected = false;
            stream?.Close();
            tcpClient?.Close();
            Debug.Log("Disconnected from server");
        }

        /// <summary>
        /// Set VR camera reference
        /// </summary>
        public void SetVRCamera(Camera camera) => vrCamera = camera;

        /// <summary>
        /// Set detection labels
        /// </summary>
        public void SetLabels(string[] labelArray) => labels = labelArray;

        /// <summary>
        /// Update detection results
        /// </summary>
        public void UpdateBoundingBoxes(Unity.InferenceEngine.Tensor<float> output, Unity.InferenceEngine.Tensor<int> labelIDs, int inputWidth, int inputHeight)
        {
            currentBoundingBoxes.Clear();
            if (output == null || labelIDs == null) return;

            int numDetections = output.shape[0];
            for (int i = 0; i < numDetections; i++)
            {
                currentBoundingBoxes.Add(new BoundingBox
                {
                    x1 = output[i, 0] / inputWidth,
                    y1 = output[i, 1] / inputHeight,
                    x2 = output[i, 2] / inputWidth,
                    y2 = output[i, 3] / inputHeight,
                    confidence = output[i, 4],
                    classId = labelIDs[i],
                    className = GetClassName(labelIDs[i])
                });
            }
        }

        /// <summary>
        /// Update current frame texture
        /// </summary>
        public void UpdateCurrentFrame(Texture texture) => lastFrameTexture = texture;
        #endregion

        #region Frame Transmission
        /// <summary>
        /// Send current frame to MegaPose server
        /// </summary>
        public void SendCurrentFrame()
        {
            if (!isConnected || isSending || lastFrameTexture == null) return;
            StartCoroutine(SendFrameCoroutine());
        }

        private IEnumerator SendFrameCoroutine()
        {
            isSending = true;

            try
            {
                // Convert texture to JPEG
                byte[] imageData = TextureToJPEG(lastFrameTexture);
                if (imageData == null) yield break;

                // Prepare frame data
                var frameData = new FrameData
                {
                    cameraData = GetCameraData(),
                    boundingBoxes = new List<BoundingBox>(currentBoundingBoxes),
                    timestamp = DateTimeOffset.UtcNow.ToUnixTimeMilliseconds()
                };

                // Send data
                yield return StartCoroutine(SendDataCoroutine(frameData, imageData));
            }
            finally
            {
                isSending = false;
            }
        }

        private IEnumerator SendDataCoroutine(FrameData frameData, byte[] imageData)
        {
            var sendTask = Task.Run(async () =>
            {
                try
                {
                    // Send JSON metadata
                    string jsonData = JsonUtility.ToJson(frameData);
                    byte[] jsonBytes = Encoding.UTF8.GetBytes(jsonData);
                    byte[] jsonSizeBytes = BitConverter.GetBytes(jsonBytes.Length);
                    
                    await stream.WriteAsync(jsonSizeBytes, 0, 4);
                    await stream.WriteAsync(jsonBytes, 0, jsonBytes.Length);

                    // Send image data
                    byte[] imageSizeBytes = BitConverter.GetBytes(imageData.Length);
                    await stream.WriteAsync(imageSizeBytes, 0, 4);
                    await stream.WriteAsync(imageData, 0, imageData.Length);

                    await stream.FlushAsync();
                    Debug.Log($"Frame sent: {currentBoundingBoxes.Count} objects detected");
                }
                catch (Exception e)
                {
                    Debug.LogError($"Send error: {e.Message}");
                    isConnected = false;
                }
            });

            while (!sendTask.IsCompleted) yield return null;
        }
        #endregion

        #region Data Reception
        private IEnumerator ReceiveResponsesCoroutine()
        {
            while (isConnected)
            {
                yield return StartCoroutine(TryReceiveResponse());
                yield return new WaitForSeconds(0.033f);
            }
        }

        private IEnumerator TryReceiveResponse()
        {
            var receiveTask = Task.Run(async () =>
            {
                try
                {
                    if (stream?.DataAvailable == true)
                    {
                        // Read response size
                        byte[] sizeBuffer = new byte[4];
                        int bytesRead = await stream.ReadAsync(sizeBuffer, 0, 4);
                        if (bytesRead != 4) return null;

                        int responseSize = BitConverter.ToInt32(sizeBuffer, 0);
                        if (responseSize <= 0 || responseSize > 1024 * 1024) return null;

                        // Read response data
                        byte[] responseBuffer = new byte[responseSize];
                        int totalRead = 0;
                        while (totalRead < responseSize)
                        {
                            int chunkSize = await stream.ReadAsync(responseBuffer, totalRead, responseSize - totalRead);
                            if (chunkSize == 0) break;
                            totalRead += chunkSize;
                        }

                        return totalRead == responseSize ? Encoding.UTF8.GetString(responseBuffer) : null;
                    }
                }
                catch (Exception e)
                {
                    Debug.LogError($"Receive error: {e.Message}");
                    isConnected = false;
                }
                return null;
            });

            while (!receiveTask.IsCompleted) yield return null;

            string response = receiveTask.Result;
            if (!string.IsNullOrEmpty(response) && response.Contains("poses_6dof"))
            {
                megaPoseReceiver?.ProcessMegaPoseResponse(response);
            }
        }
        #endregion

        #region Helper Methods
        private CameraData GetCameraData()
        {
            if (vrCamera == null) return new CameraData();

            var transform = vrCamera.transform;
            var cameraPose = PassthroughCameraUtils.GetCameraPoseInWorld(Eye);
            var intrinsic = CalculateIntrinsicMatrix();

            return new CameraData
            {
                position = transform.position,
                rotation = transform.eulerAngles,
                forward = transform.forward,
                right = transform.right,
                up = transform.up,
                fieldOfView = vrCamera.fieldOfView,
                nearClipPlane = vrCamera.nearClipPlane,
                farClipPlane = vrCamera.farClipPlane,
                passthroughPosition = cameraPose.position,
                passthroughRotation = cameraPose.rotation,
                intrinsicMatrix = intrinsic,
                aspectRatio = vrCamera.aspect,
                imageWidth = maxImageWidth,
                imageHeight = maxImageHeight
            };
        }

        private float[] CalculateIntrinsicMatrix()
        {
            if (vrCamera == null) return new float[9];

            float fovRadians = vrCamera.fieldOfView * Mathf.Deg2Rad;
            float fy = maxImageHeight / (2f * Mathf.Tan(fovRadians / 2f));
            float fx = fy * vrCamera.aspect;
            float cx = maxImageWidth / 2f;
            float cy = maxImageHeight / 2f;

            return new float[] { fx, 0, cx, 0, fy, cy, 0, 0, 1 };
        }

        private byte[] TextureToJPEG(Texture texture)
        {
            if (texture == null) return null;

            try
            {
                var renderTexture = RenderTexture.GetTemporary(
                    Mathf.Min(texture.width, maxImageWidth),
                    Mathf.Min(texture.height, maxImageHeight),
                    0, RenderTextureFormat.ARGB32);

                Graphics.Blit(texture, renderTexture);
                RenderTexture.active = renderTexture;

                var texture2D = new Texture2D(renderTexture.width, renderTexture.height, TextureFormat.RGB24, false);
                texture2D.ReadPixels(new Rect(0, 0, renderTexture.width, renderTexture.height), 0, 0);
                texture2D.Apply();

                byte[] jpegData = texture2D.EncodeToJPG(jpegQuality);

                RenderTexture.active = null;
                RenderTexture.ReleaseTemporary(renderTexture);
                DestroyImmediate(texture2D);

                return jpegData;
            }
            catch (Exception e)
            {
                Debug.LogError($"Texture conversion error: {e.Message}");
                return null;
            }
        }

        private string GetClassName(int classId)
        {
            return (labels != null && classId >= 0 && classId < labels.Length) ? labels[classId] : classId.ToString();
        }
        #endregion
    }
}