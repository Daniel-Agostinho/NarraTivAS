using System.Collections;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using static JSON_Reader;

public class GameController : MonoBehaviour
{
    public static JSON_Data data;

    public GameObject Introduction;
    public GameObject ScoreMatrix;
    public GameObject ResultsScreen;
    public GameObject Dilemma;

    public TextMeshProUGUI Matrix_Text;
    public TextMeshProUGUI Matrix_P1_Option1;
    public TextMeshProUGUI Matrix_P1_Option2;
    public TextMeshProUGUI Matrix_P2_Option1;
    public TextMeshProUGUI Matrix_P2_Option2;
    public TextMeshProUGUI Matrix_11_P1;
    public TextMeshProUGUI Matrix_11_P2;
    public TextMeshProUGUI Matrix_12_P1;
    public TextMeshProUGUI Matrix_12_P2;
    public TextMeshProUGUI Matrix_21_P1;
    public TextMeshProUGUI Matrix_21_P2;
    public TextMeshProUGUI Matrix_22_P1;
    public TextMeshProUGUI Matrix_22_P2;

    public TextMeshProUGUI Player1_Result;
    public TextMeshProUGUI Player2_Result;
    public Image Mask_Option1_P1;
    public Image Mask_Option2_P1;
    public Image Mask_Option1_P2;
    public Image Mask_Option2_P2;
    public Image Mask_11;
    public Image Mask_12;
    public Image Mask_21;
    public Image Mask_22;

    public TextMeshProUGUI Player_Name;
    public TextMeshProUGUI Round_Indicator;
    public TextMeshProUGUI Dilemma_Text;
    public TextMeshProUGUI Option_1_text;
    public TextMeshProUGUI Option_2_text;

    public int[,][] scoreMatrix = new int[2,2][];

    public static int currentPlayer = 0;
    public static int currentQuestion = 0;

    public static int[][] playerOptions;
    public int[][] playerScores;

    public float timer = 5.0f;

    // Start is called before the first frame update
    IEnumerator Start()
    {
        Dilemma.SetActive(false);
        Introduction.SetActive(false);
        ScoreMatrix.SetActive(false);
        ResultsScreen.SetActive(false);

        data = Read();

        BuildScoreMatrix();

        Matrix_P1_Option1.text = Matrix_P2_Option1.text = data.game.option1;
        Matrix_P1_Option2.text = Matrix_P2_Option2.text = data.game.option2;
        Matrix_11_P1.text = data.game.scorematrix_11_p1.ToString();
        Matrix_11_P2.text = data.game.scorematrix_11_p2.ToString();
        Matrix_12_P1.text = data.game.scorematrix_12_p1.ToString();
        Matrix_12_P2.text = data.game.scorematrix_12_p2.ToString();
        Matrix_21_P1.text = data.game.scorematrix_21_p1.ToString();
        Matrix_21_P2.text = data.game.scorematrix_21_p2.ToString();
        Matrix_22_P1.text = data.game.scorematrix_22_p1.ToString();
        Matrix_22_P2.text = data.game.scorematrix_22_p2.ToString();

        playerOptions = new int[data.questions.Length][];
        playerScores = new int[data.questions.Length][];

        Option_1_text.text = data.game.option1;
        Option_2_text.text = data.game.option2;

        ChangePlayerName();
        ChangeQuestionScreen();

        yield return StartCoroutine("DisplayIntroduction");
    }

    IEnumerator DisplayIntroduction()
    {
        Introduction.SetActive(true);

        yield return new WaitForSeconds(1);

        yield return StartCoroutine("DisplayScoreMatrix");
    }

    IEnumerator DisplayScoreMatrix()
    {
        ScoreMatrix.SetActive(true);

        yield return new WaitForSeconds(1);

        DisplayQuestion();
    }

    public void DisplayQuestion()
    {
        ScoreMatrix.SetActive(false);
        Dilemma.SetActive(true);
    }

    public void ChangeQuestionScreen()
    {
        int currentRound = currentQuestion + 1;
        Round_Indicator.text = "Ronda " + currentRound.ToString() + "/5";

        Dilemma_Text.text = data.questions[currentQuestion].question.text;

        playerOptions[currentQuestion] = new int[2];
        playerScores[currentQuestion] = new int[2];
    }

    public void ChangePlayerName()
    {
        if (currentPlayer == 0)
        {
            Player_Name.text = data.player1.name;
        }
        else if (currentPlayer == 1)
        {
            Player_Name.text = data.player2.name;
        }
        
    }

    private void BuildScoreMatrix()
    {
        scoreMatrix[0, 0] = new int[2];
        scoreMatrix[0, 0][0] = data.game.scorematrix_11_p1;
        scoreMatrix[0, 0][1] = data.game.scorematrix_11_p2;

        scoreMatrix[0, 1] = new int[2];
        scoreMatrix[0, 1][0] = data.game.scorematrix_12_p1;
        scoreMatrix[0, 1][1] = data.game.scorematrix_12_p2;

        scoreMatrix[1, 0] = new int[2];
        scoreMatrix[1, 0][0] = data.game.scorematrix_21_p1;
        scoreMatrix[1, 0][1] = data.game.scorematrix_21_p2;

        scoreMatrix[1, 1] = new int[2];
        scoreMatrix[1, 1][0] = data.game.scorematrix_22_p1;
        scoreMatrix[1, 1][1] = data.game.scorematrix_22_p2;
    }

    public void ChangePlayer()
    {
        if (currentPlayer == 0)
        {
            currentPlayer = 1;

            ChangePlayerName();
            DisplayQuestion();
        }
        else if (currentPlayer == 1)
        {
            playerScores[currentQuestion] = scoreMatrix[playerOptions[currentQuestion][0], playerOptions[currentQuestion][1]];

            StartCoroutine(ShowResults());

            
        }
    }

    public IEnumerator ShowResults()
    {
        Matrix_Text.enabled = false;
        Round_Indicator.enabled = true;
        Dilemma.SetActive(false);
        ScoreMatrix.SetActive(true);
        ResultsScreen.SetActive(true);

        Player1_Result.text = data.player1.name + " - " + playerScores[currentQuestion][0].ToString();
        Player2_Result.text = data.player2.name + " - " + playerScores[currentQuestion][1].ToString();

        if (playerOptions[currentQuestion][0] == 0 && playerOptions[currentQuestion][1] == 0)
        {
            Mask_Option1_P1.enabled = false;
            Mask_Option1_P2.enabled = false;
            Mask_11.enabled = false;
        }
        else if (playerOptions[currentQuestion][0] == 0 && playerOptions[currentQuestion][1] == 1)
        {
            Mask_Option1_P1.enabled = false;
            Mask_Option2_P2.enabled = false;
            Mask_12.enabled = false;
        }
        else if (playerOptions[currentQuestion][0] == 1 && playerOptions[currentQuestion][1] == 0)
        {
            Mask_Option2_P1.enabled = false;
            Mask_Option1_P2.enabled = false;
            Mask_21.enabled = false;
        }
        else if (playerOptions[currentQuestion][0] == 1 && playerOptions[currentQuestion][1] == 1)
        {
            Mask_Option2_P1.enabled = false;
            Mask_Option2_P2.enabled = false;
            Mask_22.enabled = false;
        }
        Debug.Log("Mostrar matriz.");

        yield return new WaitForSeconds(5);

        Debug.Log("Mudar questão.");

        if (currentQuestion < data.questions.Length - 1)
        {
            currentPlayer = 0;
            currentQuestion += 1;

            ChangePlayerName();
            ChangeQuestionScreen();
            DisplayQuestion();
        }
        else
        {
            Dilemma.SetActive(false);
            ScoreMatrix.SetActive(true);

            // ADD HIGHLIGHT FOR RESULTS
        }
    }
}
