using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using TMPro;

namespace PassthroughCameraSamples.Visualization
{
    public class AxisVisualizerXR : MonoBehaviour
    {
        [Header("Axis Configuration")]
        [SerializeField] private float axisLength = 1.0f;
        [SerializeField] private float axisThickness = 0.01f;
        [SerializeField] private float arrowSize = 0.05f;
        [SerializeField] private bool showLabels = true;
        [SerializeField] private float labelSize = 0.1f;
        [SerializeField] private float labelOffset = 0.1f;

        [Header("Colors")]
        [SerializeField] private Color xAxisColor = Color.red;
        [SerializeField] private Color yAxisColor = Color.green;
        [SerializeField] private Color zAxisColor = Color.blue;

        [Header("Materials")]
        [SerializeField] private bool useUnlitShader = true; // Pour une meilleure visibilité en passthrough

        [Header("Visibility")]
        [SerializeField] private bool alwaysOnTop = false; // Rendre les axes toujours visibles
        [SerializeField] private int renderQueue = 3000; // Pour contrôler l'ordre de rendu

        private GameObject xAxis, yAxis, zAxis;
        private GameObject xArrow, yArrow, zArrow;
        private GameObject xLabel, yLabel, zLabel;

        void Start()
        {
            CreateAxisVisualization();
        }

        void CreateAxisVisualization()
        {
            // Créer le conteneur principal
            GameObject axisContainer = new GameObject("AxisVisualization");
            axisContainer.transform.SetParent(transform);
            axisContainer.transform.localPosition = Vector3.zero;
            axisContainer.transform.localRotation = Quaternion.identity;

            // Créer les matériaux si nécessaire
            Material xMat = CreateAxisMaterial(xAxisColor);
            Material yMat = CreateAxisMaterial(yAxisColor);
            Material zMat = CreateAxisMaterial(zAxisColor);

            // Créer les axes
            xAxis = CreateAxis("X_Axis", Vector3.right, axisLength, xMat, axisContainer.transform);
            yAxis = CreateAxis("Y_Axis", Vector3.up, axisLength, yMat, axisContainer.transform);
            zAxis = CreateAxis("Z_Axis", Vector3.forward, axisLength, zMat, axisContainer.transform);

            // Créer les flèches
            xArrow = CreateArrow("X_Arrow", Vector3.right, axisLength, xMat, axisContainer.transform);
            yArrow = CreateArrow("Y_Arrow", Vector3.up, axisLength, yMat, axisContainer.transform);
            zArrow = CreateArrow("Z_Arrow", Vector3.forward, axisLength, zMat, axisContainer.transform);

            // Créer les labels si activés
            if (showLabels)
            {
                xLabel = CreateLabel("X", Vector3.right * (axisLength + labelOffset), xAxisColor, axisContainer.transform);
                yLabel = CreateLabel("Y", Vector3.up * (axisLength + labelOffset), yAxisColor, axisContainer.transform);
                zLabel = CreateLabel("Z", Vector3.forward * (axisLength + labelOffset), zAxisColor, axisContainer.transform);
            }

            // Ajouter une sphère à l'origine pour mieux visualiser le centre
            GameObject origin = GameObject.CreatePrimitive(PrimitiveType.Sphere);
            origin.name = "Origin";
            origin.transform.SetParent(axisContainer.transform);
            origin.transform.localPosition = Vector3.zero;
            origin.transform.localScale = Vector3.one * (axisThickness * 2);
            origin.GetComponent<Renderer>().material = CreateAxisMaterial(Color.white);

            // Désactiver les colliders pour éviter les interférences
            DisableCollidersRecursive(axisContainer);
        }

        Material CreateAxisMaterial(Color color)
        {
            Material mat;


            if (useUnlitShader)
            {
                mat = new Material(Shader.Find("Unlit/Color"));
            }
            else
            {
                mat = new Material(Shader.Find("Standard"));
            }

            mat.color = color;

            // Configuration pour la visibilité
            if (alwaysOnTop)
            {
                mat.renderQueue = renderQueue;
                mat.SetInt("_ZTest", (int)UnityEngine.Rendering.CompareFunction.Always);
            }

            return mat;
        }

        GameObject CreateAxis(string name, Vector3 direction, float length, Material mat, Transform parent)
        {
            GameObject axis = GameObject.CreatePrimitive(PrimitiveType.Cylinder);
            axis.name = name;
            axis.transform.SetParent(parent);

            // Positionner et orienter l'axe
            axis.transform.localPosition = direction * (length / 2);
            axis.transform.localScale = new Vector3(axisThickness, length / 2, axisThickness);

            // Orienter le cylindre dans la bonne direction
            if (direction == Vector3.right)
                axis.transform.localRotation = Quaternion.Euler(0, 0, 90);
            else if (direction == Vector3.forward)
                axis.transform.localRotation = Quaternion.Euler(90, 0, 0);

            axis.GetComponent<Renderer>().material = mat;

            return axis;
        }

        GameObject CreateArrow(string name, Vector3 direction, float length, Material mat, Transform parent)
        {
            // Créer une pyramide avec des cubes car Unity n'a pas de primitive Cone
            GameObject arrow = new GameObject(name);
            arrow.transform.SetParent(parent);
            arrow.transform.localPosition = direction * length;

            // Base de la flèche (cube aplati)
            GameObject arrowBase = GameObject.CreatePrimitive(PrimitiveType.Cube);
            arrowBase.transform.SetParent(arrow.transform);
            arrowBase.transform.localPosition = Vector3.zero;
            arrowBase.transform.localScale = new Vector3(arrowSize, arrowSize * 0.3f, arrowSize);
            arrowBase.GetComponent<Renderer>().material = mat;
            Destroy(arrowBase.GetComponent<Collider>());

            // Pointe de la flèche (petit cube)
            GameObject arrowTip = GameObject.CreatePrimitive(PrimitiveType.Cube);
            arrowTip.transform.SetParent(arrow.transform);
            arrowTip.transform.localPosition = direction * (arrowSize * 0.5f);
            arrowTip.transform.localScale = new Vector3(arrowSize * 0.5f, arrowSize * 0.5f, arrowSize * 0.5f);
            arrowTip.GetComponent<Renderer>().material = mat;
            Destroy(arrowTip.GetComponent<Collider>());

            // Orienter la flèche dans la bonne direction
            if (direction == Vector3.right)
                arrow.transform.localRotation = Quaternion.Euler(0, 0, 90);
            else if (direction == Vector3.up)
                arrow.transform.localRotation = Quaternion.Euler(0, 0, 0);
            else if (direction == Vector3.forward)
                arrow.transform.localRotation = Quaternion.Euler(90, 0, 0);

            return arrow;
        }

        GameObject CreateLabel(string text, Vector3 position, Color color, Transform parent)
        {
            GameObject labelObj = new GameObject($"Label_{text}");
            labelObj.transform.SetParent(parent);
            labelObj.transform.localPosition = position;

            // Ajouter TextMeshPro
            TextMeshPro tmp = labelObj.AddComponent<TextMeshPro>();
            tmp.text = text;
            tmp.fontSize = labelSize;
            tmp.color = color;
            tmp.alignment = TextAlignmentOptions.Center;
            tmp.rectTransform.sizeDelta = new Vector2(labelSize * 2, labelSize * 2);

            return labelObj;
        }

        void DisableCollidersRecursive(GameObject obj)
        {
            Collider[] colliders = obj.GetComponentsInChildren<Collider>();
            foreach (Collider col in colliders)
            {
                col.enabled = false;
            }
        }

        // Méthodes publiques pour contrôler la visualisation
        public void SetAxisLength(float length)
        {
            axisLength = length;
            // Recréer la visualisation
            foreach (Transform child in transform)
            {
                Destroy(child.gameObject);
            }
            CreateAxisVisualization();
        }

        public void SetVisibility(bool visible)
        {
            gameObject.SetActive(visible);
        }

        public void SetPosition(Vector3 position)
        {
            transform.position = position;
        }

        public void ShowAtObject(GameObject targetObject)
        {
            if (targetObject != null)
            {
                transform.position = targetObject.transform.position;
            }
        }

        // Méthode pour afficher temporairement à une position
        public void FlashAtPosition(Vector3 position, float duration = 2f)
        {
            StopAllCoroutines();
            transform.position = position;
            gameObject.SetActive(true);
            StartCoroutine(HideAfterDelay(duration));
        }

        IEnumerator HideAfterDelay(float delay)
        {
            yield return new WaitForSeconds(delay);
            gameObject.SetActive(false);
        }
    }
}