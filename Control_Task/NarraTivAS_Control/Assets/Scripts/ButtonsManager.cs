using UnityEngine;
using UnityEngine.EventSystems;

public class ButtonsManager : MonoBehaviour, IPointerUpHandler
{
    public GameController GC;

    void Start()
    {
        GC = GameObject.Find("GameController").GetComponent<GameController>();
    }

    public void OnPointerUp(PointerEventData pointerEventData)
    {
        if (gameObject.name.Equals("Option_1"))
        {
            GameController.playerOptions[GameController.currentQuestion][GameController.currentPlayer] = GameController.leftOption;

            GC.ChangePlayer();
        }
        else if (gameObject.name.Equals("Option_2"))
        {
            GameController.playerOptions[GameController.currentQuestion][GameController.currentPlayer] = GameController.rightOption;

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
    }
}
