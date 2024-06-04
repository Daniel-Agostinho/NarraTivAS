using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.Networking;
using static JSON_Reader;
using static JSON_Writer;
using System.IO;
using System;

public class GameController : MonoBehaviour
{
    public static Game_Data data;
    //public static Results_Data results;

    public StreamWriter log_data;
    public StreamWriter devices_log_data;

    private string devices_log_name;
    private string devices_log_path;

    private string logfile_name;
    private string logfile_path;

    private string header;

    public static bool triggers = false;
    private float trigger;
    private float question_trigger;
    private float next_player_trigger;
    public static float left_option_trigger;
    public static float right_option_trigger;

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

    public DateTime[] question_times;
    public static DateTime[] answer_times;

    public int generalScore_Player1 = 0;
    public int generalScore_Player2 = 0;

    public static string URI = "";

    public DateTime score_timestamp;

    public JSON_Writer.Question[] question_results;

    private void Awake()
    {
        URI = "https://www.neurohab.pt/narrativas/match/" + ReadInputText.match_ID;

        // Devices log
        devices_log_name = "devices_" + ReadInputText.family_ID + "_" + ReadInputText.player1_ID + "_" + ReadInputText.player2_ID + "_M" + ReadInputText.match_ID + ".txt";

        // Log file path
        logfile_name = ReadInputText.family_ID + "_" + ReadInputText.player1_ID + "_" + ReadInputText.player2_ID + "_M" + ReadInputText.match_ID + ".txt";
        
        // Windows path
        devices_log_path = "E:/NarraTivAS/Control_Task/NarraTivAS_Control/logfiles/" + devices_log_name;
        logfile_path = "E:/NarraTivAS/Control_Task/NarraTivAS_Control/logfiles/" + logfile_name; 

        // Android path
        // devices_log_path = Application.persistentDataPath + '/' + devices_log_name;
        // logfile_path = Application.persistentDataPath + '/' + logfile_name;

        // Create devices log file
        devices_log_data = new StreamWriter(devices_log_path);
        devices_log_data.AutoFlush = true;

        string devices_header = "Player ID Device";

        WriteStream(devices_log_data, devices_header);

        string device_P1 = "P1 " + ReadInputText.player1_ID + " " + ReadInputText.device_P1;
        string device_P2 = "P2 " + ReadInputText.player2_ID + " " + ReadInputText.device_P2;

        WriteStream(devices_log_data, device_P1);
        WriteStream(devices_log_data, device_P2);

        devices_log_data.Close();
        devices_log_data.Dispose();

        // Create log file
        log_data = new StreamWriter(logfile_path);
        log_data.AutoFlush = true;

        header = "Timestamp Triggers";

        WriteStream(log_data, header);
    }

    // Start is called before the first frame update
    IEnumerator Start()
    {
        Dilemma.SetActive(false);
        Introduction.SetActive(false);
        ScoreMatrix.SetActive(false);
        ResultsScreen.SetActive(false);
        GeneralScores.SetActive(false);
        ChangePlayerScreen.SetActive(false);
        ShowScoresScreen.SetActive(false);

        yield return StartCoroutine(JSON_Reader.JSON_Loader(URI));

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

        question_times = new DateTime[2];
        answer_times = new DateTime[2];

        question_results = new JSON_Writer.Question[data.questions.Length];

        RandomizeOptions();

        StartCoroutine(LoadInterest(data.player1.interest_picture, Results_Interest_P1));
        StartCoroutine(LoadInterest(data.player2.interest_picture, Results_Interest_P2));
        StartCoroutine(LoadInterest(data.player1.interest_picture, GeneralScore_Interest_P1));
        StartCoroutine(LoadInterest(data.player2.interest_picture, GeneralScore_Interest_P2));

        RandomizePlayer();
        ChangePlayerName();
        ChangeQuestionScreen();

        trigger = 1; // Start trigger

        LogData(trigger);
        SendTriggers(trigger);

        DisplayIntroduction();
    }

    public void DisplayIntroduction()
    {
        Round_Indicator.enabled = false;
        Introduction.SetActive(true);

        trigger = 3; // Introduction trigger

        LogData(trigger);
        SendTriggers(trigger);
    }

    public void DisplayScoreMatrix()
    {
        ScoreMatrix.SetActive(true);

        trigger = 4; // Score Matrix trigger

        LogData(trigger);
        SendTriggers(trigger);
    }

    public void DisplayChangePlayerScreen()
    {
        ChangePlayerScreen.SetActive(true);

        LogData(next_player_trigger);
        SendTriggers(next_player_trigger);
    }

    public void DisplayQuestion()
    {
        ScoreMatrix.SetActive(false);
        ChangePlayerScreen.SetActive(false);
        Round_Indicator.enabled = true;
        Dilemma.SetActive(true);

        DateTime question_timestamp = DateTime.Now;

        question_times[currentPlayer] = question_timestamp;

        LogData(question_trigger);
        SendTriggers(question_trigger);
    }

    public void ChangeQuestionScreen()
    {
        int currentRound = currentQuestion + 1;
        int n_questions = data.questions.Length;

        Round_Indicator.text = "Ronda " + currentRound.ToString() + "/" + n_questions.ToString();

        Dilemma_Text.text = data.questions[currentQuestion].question.text;

        playerOptions[currentQuestion] = new int[2];
        playerScores[currentQuestion] = new int[2];
    }

    public void RandomizePlayer()
    {
        var random = new System.Random();

        currentPlayer = random.Next(2);

        if (currentPlayer == 0)
        {
            question_trigger = 11;
            next_player_trigger = 31;
        }
        else if (currentPlayer == 1)
        {
            question_trigger = 12;
            next_player_trigger = 32;
        }
    }

    public void RandomizeOptions()
    {
        var random = new System.Random();

        leftOption = random.Next(2);

        if (leftOption == 0)
        {

            rightOption = 1;

            left_option_trigger = 21;
            right_option_trigger = 22;

            Option_L_text.text = data.game.option1;
            Option_R_text.text = data.game.option2;
        }
        else if (leftOption == 1)
        {
            rightOption = 0;

            left_option_trigger = 22;
            right_option_trigger = 21;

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
                
                question_trigger = 12;
                next_player_trigger = 32;
            }
            else if (currentPlayer == 1)
            {
                currentPlayer = 0;

                question_trigger = 11;
                next_player_trigger = 31;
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

            trigger = 5; // Show scores screen trigger

            LogData(trigger);
            SendTriggers(trigger);
        }
    }

    public void StartShowResults()
    {
        StartCoroutine(ShowResults());
    }

    public IEnumerator ShowResults()
    {
        trigger = 6; // Scores trigger

        LogData(trigger);
        SendTriggers(trigger);

        Matrix_Text.enabled = false;
        ScoreMatrix_Button.gameObject.SetActive(false);
        Dilemma.SetActive(false);
        ShowScoresScreen.SetActive(false);
        ScoreMatrix.SetActive(true);
        ResultsScreen.SetActive(true);
        
        score_timestamp = DateTime.Now;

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

        trigger = 7; // General scores trigger

        LogData(trigger);
        SendTriggers(trigger);
        SaveResults();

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
        }
        else
        {
            Dilemma.SetActive(false);
            ScoreMatrix.SetActive(true);

            trigger = 2;

            LogData(trigger);
            SendTriggers(trigger);
            //SendToServer();
        }
    }

    private void SaveResults()
    {
        JSON_Writer.Question question = new JSON_Writer.Question()
        {
            match_id = data.id,
            question_id = data.questions[currentQuestion].id,
            score_time = score_timestamp.ToString(),

            answer_player1 = new Answer()
            {
                player_id = data.player1.name,
                answer = playerOptions[currentQuestion][0] + 1,
                question_time = question_times[0].ToString(),
                answer_time = answer_times[0].ToString(),
                score = playerScores[currentQuestion][0]
            },

            answer_player2 = new Answer()
            {
                player_id = data.player2.name,
                answer = playerOptions[currentQuestion][1] + 1,
                question_time = question_times[1].ToString(),
                answer_time = answer_times[1].ToString(),
                score = playerScores[currentQuestion][1]
            }
        };

        Write(question);

        // question_results[currentQuestion] = question;
    }
    /*
    private void SendToServer()
    {
        Results_Data match_results = new Results_Data()
        {
            match_id = data.id,
            questions = question_results,
            total_score_player1 = generalScore_Player1,
            total_score_player2 = generalScore_Player2
        };

        Write(match_results);
    }
    */
    IEnumerator LoadInterest(string link, Image image)
    {
        UnityWebRequest request = UnityWebRequestTexture.GetTexture(link);
        yield return request.SendWebRequest();

        Debug.Log(request.result);

        if (request.result == UnityWebRequest.Result.ConnectionError || request.result == UnityWebRequest.Result.ProtocolError)
        {
            Debug.Log(request.error);
        }
        else
        {
            Texture2D myTexture = ((DownloadHandlerTexture)request.downloadHandler).texture;
            Sprite newSprite = Sprite.Create(myTexture, new Rect(0, 0, myTexture.width, myTexture.height), new Vector2(0.0f, 0.0f));

            image.sprite = newSprite;
        }
    }

    public void LogData(float trigger)
    {
        string Timestamp = DateTime.Now.ToString("hh:mm:ss.ffffff");

        string log_line = Timestamp + " " + trigger;

        WriteStream(log_data, log_line);
    }

    private void WriteStream(StreamWriter sw, string lineContent)
    {
        Debug.Log(lineContent);
        sw.WriteLine(lineContent);
    }

    public void SendTriggers(float trigger)
    {
        if (triggers)
        {
            Communication.SendTriggers(trigger.ToString());
        }
    }
}
