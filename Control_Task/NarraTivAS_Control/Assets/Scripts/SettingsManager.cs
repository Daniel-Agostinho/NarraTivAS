using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class SettingsManager : MonoBehaviour
{
    public GameObject Text_SocketSuccess;
    public GameObject Text_SocketFail;

    public GameObject Text_CommunicationSuccess;
    public GameObject Text_CommunicationFail;

    public static string communication_status = "";

    private void Awake()
    {
        InactivateAll();
    }

    void Update()
    {
        if (communication_status.Equals("Success"))
        {
            InactivateAll();

            Text_CommunicationSuccess.SetActive(true);
            GameController.triggers = true;
        }
        else if (communication_status.Equals("Fail"))
        {
            InactivateAll();

            Text_CommunicationFail.SetActive(true);
        }
        else if (communication_status.Equals("socket_created"))
        {
            InactivateAll();

            Text_SocketSuccess.SetActive(true);
        }
        else if (communication_status.Equals("socket_fail"))
        {
            InactivateAll();

            Text_SocketFail.SetActive(true);
        }
    }

    public void InactivateAll()
    {
        Text_SocketSuccess.SetActive(false);
        Text_SocketFail.SetActive(false);

        Text_CommunicationSuccess.SetActive(false);
        Text_CommunicationFail.SetActive(false);
    }

    void OnApplicationQuit()
    {
        Communication.CloseSocket();
    }
}