using UnityEngine;
using System.IO;
using UnityEngine.Networking;
using System.Collections;

public class JSON_Reader
{
    [System.Serializable]
    public class Question
    {
        public int id;
        public QuestionData question;
        public int order;
        public int match;
    }

    [System.Serializable]
    public class QuestionData
    {
        public int id;
        public string code;
        public string text;
        public string match_type;
        public int game;
    }

    [System.Serializable]
    public class Player
    {
        public int id;
        public string role;
        public string gender;
        public string name;
        public string interest_name;
        public string interest_picture;
        public bool is_asd;
        public int family;
    }

    [System.Serializable]
    public class Game
    {
        public int id;
        public string name;
        public string option1;
        public string option2;
        public int scorematrix_11_p1;
        public int scorematrix_11_p2;
        public int scorematrix_12_p1;
        public int scorematrix_12_p2;
        public int scorematrix_21_p1;
        public int scorematrix_21_p2;
        public int scorematrix_22_p1;
        public int scorematrix_22_p2;
    }

    [System.Serializable]
    public class JSON_Data
    {
        public int id;
        public Question[] questions;
        public Player player1;
        public Player player2;
        public Game game;
        public string type;
        public int session;
    }

    private static string jsonData = "";

    public static JSON_Data Read()
    {
        // Deserialize JSON data into JSON_Data object
        JSON_Data data = JsonUtility.FromJson<JSON_Data>(jsonData);

        // TEST
        Debug.Log("Player 1 Name: " + data.player1.name);

        foreach (var question in data.questions)
        {
            Debug.Log("Question Text: " + question.question.text);
        }

        return data;
    }

/*
    private static string JSON_Loader()
    {
        string jsonData = "";

        // Load JSON data from .json file in Resources folder
        TextAsset jsonFile = Resources.Load<TextAsset>("data");

        if (jsonFile != null)
        {
            jsonData = jsonFile.text;
            Debug.Log("JSON data: " + jsonData);
        }
        else
        {
            Debug.LogError("Failed to load JSON file.");
        }

        return jsonData;
    }
    */

    public static IEnumerator JSON_Loader(string URI)
    {
        using (UnityWebRequest webRequest = UnityWebRequest.Get(URI))
        {
            // Request and wait for the desired page
            yield return webRequest.SendWebRequest();

            string[] pages = URI.Split('/');
            int page = pages.Length - 1;

            if (webRequest.result == UnityWebRequest.Result.ConnectionError)
            {
                Debug.Log(pages[page] + ": Error: " + webRequest.error);
            }
            else
            {
                Debug.Log(pages[page] + ":\nReceived: " + webRequest.downloadHandler.text);
                jsonData = webRequest.downloadHandler.text;
            }
        }
    }
}
