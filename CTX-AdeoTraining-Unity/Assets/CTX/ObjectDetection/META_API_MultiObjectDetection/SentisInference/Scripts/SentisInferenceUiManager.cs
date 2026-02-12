// Copyright (c) Meta Platforms, Inc. and affiliates.

using System.Collections.Generic;
using Meta.XR.Samples;
using Oculus.Interaction.Surfaces;

using UnityEngine;
using UnityEngine.Events;
using UnityEngine.UI;

namespace PassthroughCameraSamples.MultiObjectDetection
{
    [MetaCodeSample("PassthroughCameraApiSamples-MultiObjectDetection")]
    public class SentisInferenceUiManager : MonoBehaviour
    {
        [Header("Placement configureation")]
        [SerializeField] private EnvironmentRayCastSampleManager m_environmentRaycast;
        [SerializeField] private WebCamTextureManager m_webCamTextureManager;
        private PassthroughCameraEye CameraEye => m_webCamTextureManager.Eye;

        [Header("UI display references")]
        [SerializeField] private SentisObjectDetectedUiManager m_detectionCanvas;
        [SerializeField] private RawImage m_displayImage;
        [SerializeField] private Sprite m_boxTexture;
        [SerializeField] private Color m_boxColor;
        [SerializeField] private Font m_font;
        [SerializeField] private Color m_fontColor;
        [SerializeField] private int m_fontSize = 80;
        [Space(10)]

        [Header("Interactive Bounding Box Settings")]
        [SerializeField] private Color m_boxHoverColor = Color.cyan;
        [SerializeField] private Color m_boxPressedColor = Color.green;
        [SerializeField] private Color m_interactedBoxColor = Color.yellow;
        [SerializeField] private float m_interactionDepth = 0.01f; 
        [Space(10)]

        [Header("DetectedObjectToSceneManager")]
        [SerializeField] private ObjectInstantiationManager detectedObjectToSceneManager;

        [Header("Detection configuration")]
        [SerializeField] private DetectionManager m_detectionManager;

        public UnityEvent<int> OnObjectsDetected;
        public UnityEvent<BoundingBox, int> OnBoundingBoxInteracted;

        public List<BoundingBox> BoxDrawn = new();

        private string[] m_labels;
        private List<GameObject> m_boxPool = new();
        private Transform m_displayLocation;

        // Store interaction states of bounding boxes (by stable ID)
        private Dictionary<int, bool> m_boxInteractionStates = new Dictionary<int, bool>();

        // Dictonary to map class names to stable IDs
        private Dictionary<string, int> m_classToStableId = new Dictionary<string, int>();
        private int m_nextStableId = 0;

        // Dictonary to map stable IDs to GameObjects
        private Dictionary<int, GameObject> m_stableIdToGameObject = new Dictionary<int, GameObject>();

        //bounding box data
        public struct BoundingBox
        {
            public float CenterX;
            public float CenterY;
            public float Width;
            public float Height;
            public string Label;
            public Vector3? WorldPos;
            public string ClassName;
            public bool IsInteracted;
            public int StableId;
        }

        #region Unity Functions
        private void Start()
        {
            m_displayLocation = m_displayImage.transform;
        }
        #endregion

        #region Stable ID Management
        /// <summary>
        /// Get a stable ID for a given class name.
        /// </summary>
        /// <param name="className">Class name</param>
        /// <returns>stable ID</returns>
        private int GetStableIdForClass(string className)
        {
            if (!m_classToStableId.ContainsKey(className))
            {
                m_classToStableId[className] = m_nextStableId++;
            }
            return m_classToStableId[className];
        }

        public void ResetStableIds()
        {
            m_classToStableId.Clear();
            m_nextStableId = 0;
            m_stableIdToGameObject.Clear();
        }
        #endregion

        #region Detection Functions
        public void OnObjectDetectionError()
        {
            // Clear current boxes
            ClearAnnotations();


            OnObjectsDetected?.Invoke(0);
        }
        #endregion

        #region Interaction Functions
        /// <summary>
        /// V�rifie si une bounding box a �t� interagie (par ID stable)
        /// </summary>
        /// <param name="stableId">ID stable de la bounding box</param>
        /// <returns>True si interagie, false sinon</returns>
        public bool IsBoundingBoxInteracted(int stableId)
        {
            return m_boxInteractionStates.ContainsKey(stableId) && m_boxInteractionStates[stableId];
        }

        /// <summary>
        /// D�finit l'�tat d'interaction d'une bounding box (par ID stable)
        /// </summary>
        /// <param name="stableId">ID stable de la bounding box</param>
        /// <param name="interacted">�tat d'interaction</param>
        public void SetBoundingBoxInteracted(int stableId, bool interacted)
        {
            m_boxInteractionStates[stableId] = interacted;

            // Mettre � jour la couleur de la bounding box
            if (m_stableIdToGameObject.ContainsKey(stableId) && m_stableIdToGameObject[stableId] != null)
            {
                var img = m_stableIdToGameObject[stableId].GetComponent<Image>();
                if (img != null)
                {
                    img.color = interacted ? m_interactedBoxColor : m_boxColor;
                }
            }

            // D�clencher l'�v�nement d'interaction
            if (interacted)
            {
                // Trouver la bounding box correspondante
                var box = BoxDrawn.Find(b => b.StableId == stableId);
                if (!box.Equals(default(BoundingBox)))
                {
                    box.IsInteracted = true;
                    // Mettre � jour dans la liste
                    for (int i = 0; i < BoxDrawn.Count; i++)
                    {
                        if (BoxDrawn[i].StableId == stableId)
                        {
                            BoxDrawn[i] = box;
                            break;
                        }
                    }
                    OnBoundingBoxInteracted?.Invoke(box, stableId);
                }
            }
        }

        /// <summary>
        /// Remet � z�ro tous les �tats d'interaction
        /// </summary>
        public void ResetAllInteractions()
        {
            m_boxInteractionStates.Clear();

            // Remettre toutes les bounding boxes � leur couleur originale
            foreach (var gameObject in m_stableIdToGameObject.Values)
            {
                if (gameObject != null)
                {
                    var img = gameObject.GetComponent<Image>();
                    if (img != null)
                    {
                        img.color = m_boxColor;
                    }
                }
            }
        }

        /// <summary>
        /// Obtient le nombre total de bounding boxes interagies
        /// </summary>
        /// <returns>Nombre de bounding boxes interagies</returns>
        public int GetInteractedBoxCount()
        {
            int count = 0;
            foreach (var state in m_boxInteractionStates.Values)
            {
                if (state) count++;
            }
            return count;
        }
        #endregion

        #region BoundingBoxes functions
        public void SetLabels(TextAsset labelsAsset)
        {
            //Parse neural net m_labels
            m_labels = labelsAsset.text.Split('\n');
        }

        public void SetDetectionCapture(Texture image)
        {
            m_displayImage.texture = image;
            m_detectionCanvas.CapturePosition();
        }

        public void DrawUIBoxes(Unity.InferenceEngine.Tensor<float> output, Unity.InferenceEngine.Tensor<int> labelIDs, float imageWidth, float imageHeight)
        {
            // Update canvas position
            m_detectionCanvas.UpdatePosition();

            // Clear current boxes
            ClearAnnotations();

            var displayWidth = m_displayImage.rectTransform.rect.width;
            var displayHeight = m_displayImage.rectTransform.rect.height;

            var scaleX = displayWidth / imageWidth;
            var scaleY = displayHeight / imageHeight;

            var halfWidth = displayWidth / 2;
            var halfHeight = displayHeight / 2;

            var boxesFound = output.shape[0];
            if (boxesFound <= 0)
            {
                OnObjectsDetected?.Invoke(0);
                return;
            }
            var maxBoxes = Mathf.Min(boxesFound, 200);

            OnObjectsDetected?.Invoke(maxBoxes);

            //Get the camera intrinsics
            var intrinsics = PassthroughCameraUtils.GetCameraIntrinsics(CameraEye);
            var camRes = intrinsics.Resolution;

            //Draw the bounding boxes
            for (var n = 0; n < maxBoxes; n++)
            {
                // Get bounding box center coordinates
                var centerX = output[n, 0] * scaleX - halfWidth;
                var centerY = output[n, 1] * scaleY - halfHeight;
                var perX = (centerX + halfWidth) / displayWidth;
                var perY = (centerY + halfHeight) / displayHeight;

                // Get object class name
                var classname = m_labels[labelIDs[n]].Replace(" ", "_");

                // Obtenir l'ID stable pour cette classe
                var stableId = GetStableIdForClass(classname);

                // Get the 3D marker world position using Depth Raycast
                var centerPixel = new Vector2Int(Mathf.RoundToInt(perX * camRes.x), Mathf.RoundToInt((1.0f - perY) * camRes.y));
                var ray = PassthroughCameraUtils.ScreenPointToRayInWorld(CameraEye, centerPixel);
                var worldPos = m_environmentRaycast.PlaceGameObjectByScreenPos(ray);

                // Create a new bounding box
                var box = new BoundingBox
                {
                    CenterX = centerX,
                    CenterY = centerY,
                    ClassName = classname,
                    Width = output[n, 2] * scaleX,
                    Height = output[n, 3] * scaleY,
                    Label = $"Class: {classname}",
                    WorldPos = worldPos,
                    StableId = stableId,
                    IsInteracted = IsBoundingBoxInteracted(stableId)
                };

                // Add to the list of boxes
                BoxDrawn.Add(box);

                // Draw 2D box with direct interaction using stable ID
                DrawClickableBox(box, stableId);
            }
        }

        private void ClearAnnotations()
        {
            foreach (var gameObject in m_stableIdToGameObject.Values)
            {
                gameObject?.SetActive(false);
            }
            BoxDrawn.Clear();
        }

        private void DrawClickableBox(BoundingBox box, int stableId)
        {
            GameObject panel;

            // Check if the GameObject for this stable ID already exists
            if (m_stableIdToGameObject.ContainsKey(stableId) && m_stableIdToGameObject[stableId] != null)
            {
                panel = m_stableIdToGameObject[stableId];
                panel.SetActive(true);
            }
            else
            {
                // Check for an available GameObject in the pool
                panel = GetAvailableGameObjectFromPool();
                if (panel == null)
                {
                    panel = CreateNewClickableBox(m_boxColor, stableId);
                }
                else
                {
                    // Reassign the panel to the stable ID
                    var button = panel.GetComponent<Button>();
                    if (button != null)
                    {
                        button.onClick.RemoveAllListeners();
                        button.onClick.AddListener(() => OnBoundingBoxClicked(stableId));
                    }
                }

                m_stableIdToGameObject[stableId] = panel;
                panel.SetActive(true);
            }

            var img = panel.GetComponent<Image>();
            if (img != null)
            {
                img.color = IsBoundingBoxInteracted(stableId) ? m_interactedBoxColor : m_boxColor;
            }

            //Set box position
            panel.transform.localPosition = new Vector3(box.CenterX, -box.CenterY, box.WorldPos.HasValue ? box.WorldPos.Value.z : 0.0f);
            //Set box rotation
            panel.transform.rotation = Quaternion.LookRotation(panel.transform.position - m_detectionCanvas.GetCapturedCameraPosition());
            //Set box size
            var rt = panel.GetComponent<RectTransform>();
            rt.sizeDelta = new Vector2(box.Width, box.Height);
            //Set label text
            var label = panel.transform.Find("ObjectLabel").GetComponent<Text>();
            label.text = box.Label;
            label.fontSize = 30;

            UpdateBoxCollider(panel, box.Width, box.Height);
        }

        private GameObject GetAvailableGameObjectFromPool()
        {
            foreach (var poolObject in m_boxPool)
            {
                if (poolObject != null && !poolObject.activeInHierarchy)
                {
                    bool isUsed = false;
                    foreach (var usedObject in m_stableIdToGameObject.Values)
                    {
                        if (usedObject == poolObject)
                        {
                            isUsed = true;
                            break;
                        }
                    }
                    if (!isUsed)
                    {
                        return poolObject;
                    }
                }
            }
            return null;
        }

        private GameObject CreateNewClickableBox(Color color, int stableId)
        {
            //Create the box and set image
            var panel = new GameObject("ObjectBox_" + stableId);
            _ = panel.AddComponent<CanvasRenderer>();
            var img = panel.AddComponent<Image>();
            img.color = color;
            img.sprite = m_boxTexture;
            img.type = Image.Type.Sliced;
            img.fillCenter = false;
            panel.transform.SetParent(m_displayLocation, false);

            //Create the label
            var text = new GameObject("ObjectLabel");
            _ = text.AddComponent<CanvasRenderer>();
            text.transform.SetParent(panel.transform, false);
            var txt = text.AddComponent<Text>();
            txt.font = m_font;
            txt.color = m_fontColor;
            txt.fontSize = m_fontSize;
            txt.horizontalOverflow = HorizontalWrapMode.Overflow;

            var rt2 = text.GetComponent<RectTransform>();
            rt2.offsetMin = new Vector2(20, rt2.offsetMin.y);
            rt2.offsetMax = new Vector2(0, rt2.offsetMax.y);
            rt2.offsetMin = new Vector2(rt2.offsetMin.x, 0);
            rt2.offsetMax = new Vector2(rt2.offsetMax.x, 30);
            rt2.anchorMin = new Vector2(0, 0);
            rt2.anchorMax = new Vector2(1, 1);

            CreateBoxInteraction(panel, stableId);

            m_boxPool.Add(panel);
            return panel;
        }

        private void CreateBoxInteraction(GameObject panel, int stableId)
        {
            // Create the interaction surface GameObject
            var interactionSurface = new GameObject("BoxInteractionSurface");
            interactionSurface.transform.SetParent(panel.transform, false);

            // Configurate the RectTransform for the interaction surface
            var surfaceRect = interactionSurface.AddComponent<RectTransform>();
            surfaceRect.anchorMin = Vector2.zero;
            surfaceRect.anchorMax = Vector2.one;
            surfaceRect.offsetMin = Vector2.zero;
            surfaceRect.offsetMax = Vector2.zero;

            // Add the PlaneSurface component for interaction
            var planeSurface = interactionSurface.AddComponent<PlaneSurface>();
            planeSurface.Facing = PlaneSurface.NormalFacing.Forward;

            var clippedSurface = interactionSurface.AddComponent<ClippedPlaneSurface>();
            clippedSurface.InjectPlaneSurface(planeSurface);

            // Add the BoundsClipper component to manage the size of the interaction surface
            var boundsClipper = interactionSurface.AddComponent<BoundsClipper>();
            boundsClipper.Size = Vector3.one;

            var boxCollider = interactionSurface.AddComponent<BoxCollider>();
            boxCollider.isTrigger = true;
            boxCollider.size = new Vector3(1f, 1f, m_interactionDepth);

            // Added Button component for interaction
            var button = panel.AddComponent<Button>();
            button.targetGraphic = panel.GetComponent<Image>();

            var colors = button.colors;
            colors.normalColor = m_boxColor;
            colors.highlightedColor = m_boxHoverColor;
            colors.pressedColor = m_boxPressedColor;
            colors.selectedColor = m_boxHoverColor;
            colors.colorMultiplier = 1f;
            colors.fadeDuration = 0.1f;
            button.colors = colors;

            button.onClick.AddListener(() => OnBoundingBoxClicked(stableId));

            interactionSurface.name = "BoxInteractionSurface";
        }

        private void UpdateBoxCollider(GameObject panel, float width, float height)
        {
            var interactionSurface = panel.transform.Find("BoxInteractionSurface");
            if (interactionSurface != null)
            {
                var boundsClipper = interactionSurface.GetComponent<BoundsClipper>();
                var boxCollider = interactionSurface.GetComponent<BoxCollider>();

                if (boundsClipper != null)
                {
                    // Convert width and height to world units
                    float worldWidth = width / 1000f;
                    float worldHeight = height / 1000f;

                    boundsClipper.Size = new Vector3(worldWidth, worldHeight, m_interactionDepth);
                }

                if (boxCollider != null)
                {
                    // Update the BoxCollider size based on the width and height
                    float colliderWidth = width / 1000f;
                    float colliderHeight = height / 1000f;
                    boxCollider.size = new Vector3(colliderWidth, colliderHeight, m_interactionDepth);
                }
            }
        }

        private void OnBoundingBoxClicked(int stableId)
        {
            bool currentState = IsBoundingBoxInteracted(stableId);
            SetBoundingBoxInteracted(stableId, !currentState);
            var box = BoxDrawn.Find(b => b.StableId == stableId);
            if (!box.Equals(default(BoundingBox)))
            {
                var className = box.ClassName;
                var coordinates = new Vector3(box.CenterX, box.CenterY, box.WorldPos.HasValue ? box.WorldPos.Value.z : 0.0f);
                detectedObjectToSceneManager.ObjectInstantiation(className, IsBoundingBoxInteracted(stableId), (Vector2)coordinates);
            }
        }
        #endregion
    }
}