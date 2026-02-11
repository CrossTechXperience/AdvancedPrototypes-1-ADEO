using UnityEngine;
using System.Collections;
using PassthroughCameraSamples;
using UnityEngine.UI;

public class WebCamTextureAssignerImproved : MonoBehaviour
{
    private WebCamTextureManagerImproved webCamTextureManager = null;

    [SerializeField] private RawImage m_left_image;
    [SerializeField] private RawImage m_right_image;

    // Ajout de variables pour suivre les dernières textures
    private Texture2D lastLeftTexture = null;
    private Texture2D lastRightTexture = null;

    private IEnumerator Start()
    {
        // Attendre l'initialisation du WebCamTextureManagerImproved
        while (webCamTextureManager == null)
        {
            webCamTextureManager = FindFirstObjectByType<WebCamTextureManagerImproved>();
            yield return null;
        }

        // Attendre que les textures soient disponibles
        while (webCamTextureManager.GetLeftFrame() == null || webCamTextureManager.GetRightFrame() == null)
        {
            yield return null;
        }

        // Initialiser les textures
        UpdateTextures();
    }

    private void Update()
    {
        if (webCamTextureManager == null)
            return;

        // Vérifier si de nouvelles textures sont disponibles
        Texture2D leftFrame = webCamTextureManager.GetLeftFrame();
        Texture2D rightFrame = webCamTextureManager.GetRightFrame();

        if (leftFrame != lastLeftTexture || rightFrame != lastRightTexture)
        {
            UpdateTextures();
        }
    }

    private void UpdateTextures()
    {
        // Récupérer les dernières frames
        lastLeftTexture = webCamTextureManager.GetLeftFrame();
        lastRightTexture = webCamTextureManager.GetRightFrame();

        // Toujours afficher les deux textures sur leurs renderers respectifs
        m_left_image.texture = lastLeftTexture;
        m_right_image.texture = lastRightTexture;
    }

    // Méthodes utilitaires pour accéder aux textures depuis d'autres scripts
    public Texture2D GetLeftTexture() => lastLeftTexture;
    public Texture2D GetRightTexture() => lastRightTexture;
    public Texture2D GetActiveTexture() => webCamTextureManager.LeftWebCamTexture.isPlaying ? lastLeftTexture : lastRightTexture;
}