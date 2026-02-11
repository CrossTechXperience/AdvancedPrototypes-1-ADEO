using UnityEngine;
using UnityEngine.SceneManagement;

public class OnTriggerObjectDetected : MonoBehaviour
{
    private void OnTriggerEnter(Collider other)
    {
        SceneManager.LoadScene(this.gameObject.name);
    }
}
