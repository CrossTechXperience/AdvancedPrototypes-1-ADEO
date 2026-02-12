using System;
using System.Collections;
using Meta.XR.Samples;

using UnityEngine;

namespace PassthroughCameraSamples.MultiObjectDetection
{
    [MetaCodeSample("PassthroughCameraApiSamples-MultiObjectDetection")]
    public class SentisInferenceRunManager : MonoBehaviour
    {
        [Header("Sentis Model config")]
        [SerializeField] private Vector2Int m_inputSize = new(640, 640);
        [SerializeField] private Unity.InferenceEngine.BackendType m_backend = Unity.InferenceEngine.BackendType.CPU;
        [SerializeField] private Camera VRCamera;
        [SerializeField] private Unity.InferenceEngine.ModelAsset m_sentisModel;
        [SerializeField] private int m_layersPerFrame = 25;
        [SerializeField] private TextAsset m_labelsAsset;

        public bool IsModelLoaded { get; private set; } = false;

        [Header("UI display references")]
        [SerializeField] private SentisInferenceUiManager m_uiInference;

        [Header("TCP Frame Sender")]
        [SerializeField] private TCPServer m_tcpFrameSender;

        [Header("[Editor Only] Convert to Sentis")]
        public Unity.InferenceEngine.ModelAsset OnnxModel;
        [SerializeField, Range(0, 1)] private float m_iouThreshold = 0.6f;
        [SerializeField, Range(0, 1)] private float m_scoreThreshold = 0.23f;
        [Space(40)]

        private Unity.InferenceEngine.Worker m_engine;
        private IEnumerator m_schedule;
        private bool m_started = false;
        private Unity.InferenceEngine.Tensor<float> m_input;
        private int m_download_state = 0;
        private Unity.InferenceEngine.Tensor<float> m_output;
        private Unity.InferenceEngine.Tensor<int> m_labelIDs;
        private Unity.InferenceEngine.Tensor<float> m_pullOutput;
        private Unity.InferenceEngine.Tensor<int> m_pullLabelIDs;
        private bool m_isWaiting = false;

        private string[] m_labels;

        #region Unity Functions
        private IEnumerator Start()
        {
            yield return new WaitForSeconds(0.05f);

            // Label loading and model loading
            LoadLabels();
            m_uiInference.SetLabels(m_labelsAsset);
            LoadModel();

            // Initialize TCPFrameSendera
            if (m_tcpFrameSender == null)
            {
                m_tcpFrameSender = GetComponent<TCPServer>();
                if (m_tcpFrameSender == null)
                {
                    Debug.LogWarning("TCPFrameSender not found.");
                }
            }

            // Configurate TCPFrameSender
            if (m_tcpFrameSender != null)
            {
                m_tcpFrameSender.SetVRCamera(VRCamera);
                m_tcpFrameSender.SetLabels(m_labels);
            }
        }

        private void Update()
        {
            InferenceUpdate();
        }

        private void OnDestroy()
        {
            if (m_schedule != null)
            {
                StopCoroutine(m_schedule);
            }
            m_input?.Dispose();
            m_engine?.Dispose();

        }
        #endregion

        #region Public Functions
        public void RunInference(Texture targetTexture)
        {

            // Update TCPFrameSender with the current target texture
            if (m_tcpFrameSender != null && targetTexture != null)
            {
                m_tcpFrameSender.UpdateCurrentFrame(targetTexture);
            }

            if (!m_started)
            {
                m_input?.Dispose();
                if (!targetTexture)
                {
                    return;
                }

                m_uiInference.SetDetectionCapture(targetTexture);
                m_input = Unity.InferenceEngine.TextureConverter.ToTensor(targetTexture, m_inputSize.x, m_inputSize.y, 3);
                m_schedule = m_engine.ScheduleIterable(m_input);
                m_download_state = 0;
                m_started = true;
            }
        }

        public bool IsRunning()
        {
            return m_started;
        }

        public bool IsTCPConnected()
        {
            return m_tcpFrameSender != null && m_tcpFrameSender.isConnected;
        }
        #endregion

        #region Inference Functions
        private void LoadLabels()
        {
            if (m_labelsAsset != null)
            {
                string[] lines = m_labelsAsset.text.Split('\n');
                m_labels = new string[lines.Length];
                for (int i = 0; i < lines.Length; i++)
                {
                    m_labels[i] = lines[i].Trim();
                }
                Debug.Log($"Chargé {m_labels.Length} labels");
            }
        }

        private void LoadModel()
        {
            var model = Unity.InferenceEngine.ModelLoader.Load(m_sentisModel);
            Debug.Log($"Sentis model loaded correctly with iouThreshold: {m_iouThreshold} and scoreThreshold: {m_scoreThreshold}");
            m_engine = new Unity.InferenceEngine.Worker(model, m_backend);
            var input = Unity.InferenceEngine.TextureConverter.ToTensor(new Texture2D(m_inputSize.x, m_inputSize.y), m_inputSize.x, m_inputSize.y, 3);
            m_engine.Schedule(input);
            IsModelLoaded = true;
        }

        private void InferenceUpdate()
        {
            if (m_started)
            {
                try
                {
                    if (m_download_state == 0)
                    {
                        var it = 0;
                        while (m_schedule.MoveNext())
                        {
                            if (++it % m_layersPerFrame == 0)
                                return;
                        }
                        m_download_state = 1;
                    }
                    else
                    {
                        GetInferencesResults();
                    }
                }
                catch (Exception e)
                {
                    Debug.LogError($"Sentis error: {e.Message}");
                }
            }
        }

        private void PollRequestOuput()
        {
            m_pullOutput = m_engine.PeekOutput(0) as Unity.InferenceEngine.Tensor<float>;
            if (m_pullOutput.dataOnBackend != null)
            {
                m_pullOutput.ReadbackRequest();
                m_isWaiting = true;
            }
            else
            {
                Debug.LogError("Sentis: No data output m_output");
                m_download_state = 4;
            }
        }

        private void PollRequestLabelIDs()
        {
            m_pullLabelIDs = m_engine.PeekOutput(1) as Unity.InferenceEngine.Tensor<int>;
            if (m_pullLabelIDs.dataOnBackend != null)
            {
                m_pullLabelIDs.ReadbackRequest();
                m_isWaiting = true;
            }
            else
            {
                Debug.LogError("Sentis: No data output m_labelIDs");
                m_download_state = 4;
            }
        }

        private void GetInferencesResults()
        {
            switch (m_download_state)
            {
                case 1:
                    if (!m_isWaiting)
                    {
                        PollRequestOuput();
                    }
                    else
                    {
                        if (m_pullOutput.IsReadbackRequestDone())
                        {
                            m_output = m_pullOutput.ReadbackAndClone();
                            m_isWaiting = false;

                            if (m_output.shape[0] > 0)
                            {
                                Debug.Log("Sentis: m_output ready");
                                m_download_state = 2;
                            }
                            else
                            {
                                Debug.LogError("Sentis: m_output empty");
                                m_download_state = 4;
                            }
                        }
                    }
                    break;
                case 2:
                    if (!m_isWaiting)
                    {
                        PollRequestLabelIDs();
                    }
                    else
                    {
                        if (m_pullLabelIDs.IsReadbackRequestDone())
                        {
                            m_labelIDs = m_pullLabelIDs.ReadbackAndClone();
                            m_isWaiting = false;

                            if (m_labelIDs.shape[0] > 0)
                            {
                                Debug.Log("Sentis: m_labelIDs ready");
                                m_download_state = 3;
                            }
                            else
                            {
                                Debug.LogError("Sentis: m_labelIDs empty");
                                m_download_state = 4;
                            }
                        }
                    }
                    break;
                case 3:
                    // Update bouding boxes in TCPFrameSender and UI
                    if (m_tcpFrameSender != null)
                    {
                        m_tcpFrameSender.UpdateBoundingBoxes(m_output, m_labelIDs, m_inputSize.x, m_inputSize.y);
                    }

                    m_uiInference.DrawUIBoxes(m_output, m_labelIDs, m_inputSize.x, m_inputSize.y);
                    m_download_state = 5;
                    break;
                case 4:
                    m_uiInference.OnObjectDetectionError();
                    m_download_state = 5;
                    break;
                case 5:
                    m_download_state++;
                    m_started = false;
                    m_output?.Dispose();
                    m_labelIDs?.Dispose();
                    break;
            }
        }
        #endregion
    }
}