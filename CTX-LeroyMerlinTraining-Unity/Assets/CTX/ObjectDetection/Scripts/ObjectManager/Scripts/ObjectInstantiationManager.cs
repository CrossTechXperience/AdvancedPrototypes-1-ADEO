using System;
using System.Collections;
using UnityEngine;

public class ObjectInstantiationManager : MonoBehaviour
{
    [Header("List of every 3D models available for training")]
    [SerializeField] private GameObject objectList;
    [Header("Default spawn position when the pose estimation is not running")]
    [SerializeField] private GameObject spawnPosition;

    private void Start()
    {
        AddObjectToSceneComponent();
        
    }
    void Update()
    {

    }

    private void AddObjectToSceneComponent()
    {
        if(objectList == null)
        {
            Debug.LogError("Object List is not assigned in DetectedObjectToSceneManager.");
            return;
        }
        else
        {
            foreach (Transform child in objectList.transform)
            {
                child.gameObject.AddComponent<OnTriggerObjectDetected>();
            }
        }
    }

    public void ObjectInstantiation(string className, bool boxState, Vector3 spawnPos)
    {
        foreach (Transform child in objectList.transform)
        {
            // Check if the child name matches the className, ignoring case and leading/trailing spaces
            if (string.Equals(className.Trim(), child.name, StringComparison.OrdinalIgnoreCase) ||
                string.Equals(className, child.name, StringComparison.OrdinalIgnoreCase))
            {
                if (boxState)
                {
                    child.gameObject.SetActive(true);
                    StartCoroutine(UpdateObjectPosition(child.gameObject,spawnPos));
                }
                else
                {
                    child.gameObject.SetActive(false);
                }
            }
        }
    }

    private IEnumerator UpdateObjectPosition(GameObject Object,Vector3 spawnPos)
    {
        if (Object.gameObject.activeSelf)
        {
            while (true)
            {
                // Update the position of the object to the spawn position
                spawnPos.z = spawnPos.z == 0f ? spawnPosition.transform.position.z : spawnPos.z;
                Object.transform.position = spawnPosition.transform.position;
                // Wait 5 miliseconds before the next update
                yield return new WaitForSeconds(5f);
                if(!Object.gameObject.activeSelf)
                {
                    // If the object is not active, stop the coroutine
                    yield break;
                }
            }
        }
    }
}
