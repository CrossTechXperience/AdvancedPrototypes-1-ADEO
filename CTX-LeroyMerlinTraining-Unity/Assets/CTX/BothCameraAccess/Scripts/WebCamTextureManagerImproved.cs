using System.Collections;
using System.Linq;
using Meta.XR.Samples;
using Unity.Hierarchy;
using Unity.VisualScripting;
using UnityEngine;
using UnityEngine.Assertions;
using PCD = PassthroughCameraSamples.PassthroughCameraDebugger;

namespace PassthroughCameraSamples
{
    public class WebCamTextureManagerImproved : MonoBehaviour
    {
        [SerializeField] private Vector2Int requestedResolution;
        [SerializeField] private PassthroughCameraPermissions cameraPermissions;
        [SerializeField] private float switchInterval = 0.1f; // 10 FPS
        [SerializeField] private int bufferFrames = 3; // Nombre de frames à buffer pour éviter les textures noires

        // Exposer les deux textures en même temps
        public WebCamTexture LeftWebCamTexture { get; private set; }
        public WebCamTexture RightWebCamTexture { get; private set; }

        // Copies des dernières frames valides
        private Texture2D lastLeftFrame;
        private Texture2D lastRightFrame;

        private bool hasPermission;
        private bool isInitialized = false;
        private bool isLeftActive = true;

        private void Awake()
        {
            Debug.Log($"{nameof(WebCamTextureManagerImproved)}.{nameof(Awake)}() called");

#if UNITY_ANDROID
            cameraPermissions.AskCameraPermissions();
#endif
            // Force l'application à cibler 60 FPS pour un traitement rapide
            Application.targetFrameRate = 60;
        }

        private void OnEnable()
        {
            Debug.Log($"{nameof(WebCamTextureManagerImproved)}.{nameof(OnEnable)}() called");

            if (!PassthroughCameraUtils.IsSupported)
            {
                Debug.LogWarning("Passthrough Camera not supported on this device. Disabling component.");
                enabled = false;
                return;
            }

            hasPermission = PassthroughCameraPermissions.HasCameraPermission == true;
            if (!hasPermission)
            {
                Debug.LogWarning("Camera permission not granted yet. Waiting...");
                return;
            }

            StartCoroutine(Initialize());
        }

        private void OnDisable()
        {
            Debug.Log($"{nameof(WebCamTextureManagerImproved)}.{nameof(OnDisable)}() called");

            StopAllCoroutines();

            if (LeftWebCamTexture != null)
            {
                LeftWebCamTexture.Stop();
                Destroy(LeftWebCamTexture);
                LeftWebCamTexture = null;
            }

            if (RightWebCamTexture != null)
            {
                RightWebCamTexture.Stop();
                Destroy(RightWebCamTexture);
                RightWebCamTexture = null;
            }

            if (lastLeftFrame != null)
            {
                Destroy(lastLeftFrame);
                lastLeftFrame = null;
            }

            if (lastRightFrame != null)
            {
                Destroy(lastRightFrame);
                lastRightFrame = null;
            }

            isInitialized = false;
        }

        private void Update()
        {
            if (!hasPermission)
            {
                if (PassthroughCameraPermissions.HasCameraPermission == true)
                {
                    hasPermission = true;
                    StartCoroutine(Initialize());
                }
                return;
            }

            // Mettre à jour les buffers si disponibles
            UpdateFrameBuffers();
        }

        private IEnumerator Initialize()
        {
            yield return new WaitForEndOfFrame();

            while (true)
            {
                var devices = WebCamTexture.devices;
                if (PassthroughCameraUtils.EnsureInitialized() &&
                    PassthroughCameraUtils.CameraEyeToCameraIdMap.TryGetValue(PassthroughCameraEye.Left, out var leftCameraData) &&
                    PassthroughCameraUtils.CameraEyeToCameraIdMap.TryGetValue(PassthroughCameraEye.Right, out var rightCameraData))
                {
                    if (leftCameraData.index < devices.Length && rightCameraData.index < devices.Length)
                    {
                        CreateWebCamTextures(devices[leftCameraData.index].name, devices[rightCameraData.index].name);
                        StartCoroutine(CameraSwitch());
                        isInitialized = true;
                        yield break;
                    }
                }

                Debug.LogWarning($"Requested cameras not found in WebCamTexture.devices: {string.Join(", ", devices.Select(d => d.name))}");
                yield return null;
            }
        }

        private void CreateWebCamTextures(string leftDeviceName, string rightDeviceName)
        {
            var resolution = requestedResolution == Vector2Int.zero
                ? PassthroughCameraUtils.GetOutputSizes(PassthroughCameraEye.Right).OrderByDescending(size => size.x * size.y).First()
                : requestedResolution;

            LeftWebCamTexture = new WebCamTexture(leftDeviceName, resolution.x, resolution.y);
            RightWebCamTexture = new WebCamTexture(rightDeviceName, resolution.x, resolution.y);

            lastLeftFrame = new Texture2D(resolution.x, resolution.y, TextureFormat.RGBA32, false);
            lastRightFrame = new Texture2D(resolution.x, resolution.y, TextureFormat.RGBA32, false);

            Debug.Log($"WebCamTextures created with resolution {resolution.x}x{resolution.y}");
        }

        private IEnumerator CameraSwitch()
        {
            // Démarrer la première caméra
            isLeftActive = true;
            LeftWebCamTexture.Play();
            yield return new WaitForSeconds(bufferFrames * 0.033f); // Attendre quelques frames

            while (true)
            {
                if (isLeftActive)
                {
                    // Passer à la caméra droite
                    RightWebCamTexture.Play();
                    yield return new WaitForSeconds(bufferFrames * 0.033f); // Laisser le temps de démarrer
                    LeftWebCamTexture.Stop(); // Arrêter la caméra gauche
                    isLeftActive = false;
                }
                else
                {
                    // Passer à la caméra gauche
                    LeftWebCamTexture.Play();
                    yield return new WaitForSeconds(bufferFrames * 0.033f); // Laisser le temps de démarrer
                    RightWebCamTexture.Stop(); // Arrêter la caméra droite
                    isLeftActive = true;
                }

                // Attendre l'intervalle de temps spécifié
                yield return new WaitForSeconds(switchInterval);
            }
        }

        private void UpdateFrameBuffers()
        {
            if (!isInitialized) return;

            // Mettre à jour le buffer de la caméra gauche si active et prête
            if (isLeftActive && LeftWebCamTexture.isPlaying && LeftWebCamTexture.didUpdateThisFrame)
            {
                lastLeftFrame.SetPixels(LeftWebCamTexture.GetPixels());
                lastLeftFrame.Apply();
            }

            // Mettre à jour le buffer de la caméra droite si active et prête
            if (!isLeftActive && RightWebCamTexture.isPlaying && RightWebCamTexture.didUpdateThisFrame)
            {
                lastRightFrame.SetPixels(RightWebCamTexture.GetPixels());
                lastRightFrame.Apply();
            }
        }

        // Méthodes pour accéder aux dernières frames valides
        public Texture2D GetLeftFrame() => lastLeftFrame;
        public Texture2D GetRightFrame() => lastRightFrame;
    }
}

       