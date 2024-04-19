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
            GameController.playerOptions[GameController.currentQuestion][GameController.currentPlayer] = 0;
        }
        else if (gameObject.name.Equals("Option_2"))
        {
            GameController.playerOptions[GameController.currentQuestion][GameController.currentPlayer] = 1;
        }

        GC.ChangePlayer();
    }
}
