using System.Collections;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.Networking;
using static JSON_Reader;

public class GameController : MonoBehaviour
{
    public static JSON_Data data;

    public GameObject Introduction;
    public GameObject ScoreMatrix;
    public GameObject ResultsScreen;
    public GameObject Dilemma;
    public GameObject GeneralScores;
    public GameObject ChangePlayerScreen;
    public GameObject ShowScoresScreen;

    public TextMeshProUGUI PlayerName_ChangePlayerScreen;

    public TextMeshProUGUI Matrix_Text;
    public TextMeshProUGUI Matrix_Player1;
    public TextMeshProUGUI Matrix_P1_Option1;
    public TextMeshProUGUI Matrix_P1_Option2;
    public TextMeshProUGUI Matrix_Player2;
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

    public Button ScoreMatrix_Button;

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
    public Image Results_Interest_P1;
    public Image Results_Interest_P2;

    public TextMeshProUGUI Player1_GeneralScore;
    public TextMeshProUGUI Player2_GeneralScore;
    public Image GeneralScore_Interest_P1;
    public Image GeneralScore_Interest_P2;

    public TextMeshProUGUI Player_Name;
    public TextMeshProUGUI Round_Indicator;
    public TextMeshProUGUI Dilemma_Text;
    public TextMeshProUGUI Option_L_text;
    public TextMeshProUGUI Option_R_text;

    public static int leftOption;
    public static int rightOption;

    public int[,][] scoreMatrix = new int[2,2][];

    public static int currentPlayer = 0;
    public static int currentQuestion = 0;
    public static int changeRound = 0;

    public static int[][] playerOptions;
    public int[][] playerScores;

    public int generalScore_Player1 = 0;
    public int generalScore_Player2 = 0;

    public float timer = 5.0f;

    // Start is called before the first frame update
    void Start()
    {
        Dilemma.SetActive(false);
        Introduction.SetActive(false);
        ScoreMatrix.SetActive(false);
        ResultsScreen.SetActive(false);
        GeneralScores.SetActive(false);
        ChangePlayerScreen.SetActive(false);
        ShowScoresScreen.SetActive(false);

        data = Read();

        BuildScoreMatrix();

        Matrix_Player1.text = data.player1.name;
        Matrix_Player2.text = data.player2.name;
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

        RandomizeOptions();

        StartCoroutine(LoadInterest(data.player1.interest_picture, Results_Interest_P1));
        StartCoroutine(LoadInterest(data.player2.interest_picture, Results_Interest_P2));
        StartCoroutine(LoadInterest(data.player1.interest_picture, GeneralScore_Interest_P1));
        StartCoroutine(LoadInterest(data.player2.interest_picture, GeneralScore_Interest_P2));

        RandomizePlayer();
        ChangePlayerName();
        ChangeQuestionScreen();

        DisplayIntroduction();
    }

    public void DisplayIntroduction()
    {
        Round_Indicator.enabled = false;
        Introduction.SetActive(true);
    }

    public void DisplayScoreMatrix()
    {
        ScoreMatrix.SetActive(true);
    }

    public void DisplayChangePlayerScreen()
    {
        ChangePlayerScreen.SetActive(true);
    }

    public void DisplayQuestion()
    {
        ScoreMatrix.SetActive(false);
        ChangePlayerScreen.SetActive(false);
        Round_Indicator.enabled = true;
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

    public void RandomizePlayer()
    {
        var random = new System.Random();

        currentPlayer = random.Next(2);
    }

    public void RandomizeOptions()
    {
        var random = new System.Random();

        leftOption = random.Next(2);

        if (leftOption == 0)
        {

            rightOption = 1;

            Option_L_text.text = data.game.option1;
            Option_R_text.text = data.game.option2;
        }
        else if (leftOption == 1)
        {
            rightOption = 0;

            Option_L_text.text = data.game.option2;
            Option_R_text.text = data.game.option1;
        }
    }

    public void ChangePlayerName()
    {
        if (currentPlayer == 0)
        {
            Player_Name.text = data.player1.name;
            Player_Name.color = new Color32(72, 143, 6, 255);

            PlayerName_ChangePlayerScreen.text = data.player1.name;
            PlayerName_ChangePlayerScreen.color = new Color32(72, 143, 6, 255);
        }
        else if (currentPlayer == 1)
        {
            Player_Name.text = data.player2.name;
            Player_Name.color = new Color32(22, 116, 243, 255);

            PlayerName_ChangePlayerScreen.text = data.player2.name;
            PlayerName_ChangePlayerScreen.color = new Color32(22, 116, 243, 255);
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
        if (changeRound == 0)
        {
            if (currentPlayer == 0)
            {
                currentPlayer = 1;
            }
            else if (currentPlayer == 1)
            {
                currentPlayer = 0;
            }

            changeRound = 1;
            RandomizeOptions();
            ChangePlayerName();
            DisplayChangePlayerScreen();
        }
        else if (changeRound == 1)
        {
            playerScores[currentQuestion] = scoreMatrix[playerOptions[currentQuestion][0], playerOptions[currentQuestion][1]];

            changeRound = 0;

            ShowScoresScreen.SetActive(true);

            // StartCoroutine(ShowResults());
        }
    }

    public void StartShowResults()
    {
        StartCoroutine(ShowResults());
    }

    public IEnumerator ShowResults()
    {
        Matrix_Text.enabled = false;
        ScoreMatrix_Button.gameObject.SetActive(false);
        Dilemma.SetActive(false);
        ShowScoresScreen.SetActive(false);
        ScoreMatrix.SetActive(true);
        ResultsScreen.SetActive(true);

        Player1_Result.text = data.player1.name + " - " + playerScores[currentQuestion][0].ToString();
        Player2_Result.text = data.player2.name + " - " + playerScores[currentQuestion][1].ToString();

        generalScore_Player1 += playerScores[currentQuestion][0];
        generalScore_Player2 += playerScores[currentQuestion][1];

        Player1_GeneralScore.text = data.player1.name + " - " + generalScore_Player1;
        Player2_GeneralScore.text = data.player2.name + " - " + generalScore_Player2;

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

        yield return new WaitForSeconds(10);

        Mask_Option1_P1.enabled = true;
        Mask_Option1_P2.enabled = true;
        Mask_11.enabled = true;
        Mask_Option1_P1.enabled = true;
        Mask_Option2_P2.enabled = true;
        Mask_12.enabled = true;
        Mask_Option2_P1.enabled = true;
        Mask_Option1_P2.enabled = true;
        Mask_21.enabled = true;
        Mask_Option2_P1.enabled = true;
        Mask_Option2_P2.enabled = true;
        Mask_22.enabled = true;

        GeneralScores.SetActive(true);

        yield return new WaitForSeconds(10);

        GeneralScores.SetActive(false);

        if (currentQuestion < data.questions.Length - 1)
        {
            RandomizePlayer();
            
            currentQuestion += 1;
            
            RandomizeOptions();
            ChangePlayerName();
            ChangeQuestionScreen();
            DisplayChangePlayerScreen();
            // DisplayQuestion();
        }
        else
        {
            Dilemma.SetActive(false);
            ScoreMatrix.SetActive(true);
        }
    }

    IEnumerator LoadInterest(string link, Image image)
    {
        UnityWebRequest request = UnityWebRequestTexture.GetTexture(link);
        yield return request.SendWebRequest();

        if (request.result == UnityWebRequest.Result.ConnectionError || request.result == UnityWebRequest.Result.ProtocolError)
        {
            Debug.Log(request.error);
        }
        else
        {
            Texture2D myTexture = ((DownloadHandlerTexture)request.downloadHandler).texture;
            Sprite newSprite = Sprite.Create(myTexture, new Rect(0, 0, myTexture.width, myTexture.height), new Vector2(0.5f, 0.5f));

            image.sprite = newSprite;
        }
    }
}
