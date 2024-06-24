using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.SceneManagement;
using System;

public class ButtonsManager : MonoBehaviour, IPointerUpHandler
{
    public GameController GC;
    
    public string answer_timestamp;

    void Start()
    {
        GC = GameObject.Find("GameController").GetComponent<GameController>();
    }

    public void OnPointerUp(PointerEventData pointerEventData)
    {
        answer_timestamp = DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss.fff");

        if (gameObject.name.Equals("Option_1"))
        {
            GameController.playerOptions[GameController.currentQuestion][GameController.currentPlayer] = GameController.leftOption;

            GameController.answer_times[GameController.currentPlayer] = answer_timestamp;

            GC.LogData(GameController.left_option_trigger);
            GC.SendTriggers(GameController.left_option_trigger);

            GC.ChangePlayer();
        }
        else if (gameObject.name.Equals("Option_2"))
        {
            GameController.playerOptions[GameController.currentQuestion][GameController.currentPlayer] = GameController.rightOption;

            GameController.answer_times[GameController.currentPlayer] = answer_timestamp;

            GC.LogData(GameController.right_option_trigger);
            GC.SendTriggers(GameController.right_option_trigger);

            GC.ChangePlayer();
        }
        else if (gameObject.name.Equals("Intro_Button"))
        {
            GC.DisplayScoreMatrix();
        }
        else if (gameObject.name.Equals("ScoreMatrix_Button"))
        {
            GC.DisplayChangePlayerScreen();
        }
        else if (gameObject.name.Equals("ChangePlayer_Button"))
        {
            GC.DisplayQuestion();
        }
        else if (gameObject.name.Equals("ShowScores_Button"))
        {
            GC.StartShowResults();
        }
        else if (gameObject.name.Equals("Start_Button"))
        {
            SceneManager.LoadScene("Game");
        }
        else if (gameObject.name.Equals("Home_Button"))
        {
            SceneManager.LoadScene("Menu");
        }
        else if (gameObject.name.Equals("OK_Button"))
        {
            Communication.CreateSocket();

            string device_message = "Devices:" + ReadInputText.device_P1 + "," + ReadInputText.device_P2;

            Communication.SendTriggers(device_message);

            string success_message = Communication.ReceiveMessage();

            SettingsManager.communication_status = success_message;
        }
        else if (gameObject.name.Equals("Settings_Button"))
        {
            SceneManager.LoadScene("Settings");
        }
    }
}
