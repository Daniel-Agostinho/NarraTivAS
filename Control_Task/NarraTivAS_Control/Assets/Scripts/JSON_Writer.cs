using System;
using System.Collections;
using UnityEngine;
using UnityEngine.Networking;
using System.IO;

public class JSON_Writer
{
    [Serializable]
    public class Question
    {
        public int match_question;
        public string question_p1_time;
        public int answer_p1;
        public string answer_p1_time;
        public int score_p1;
        public string question_p2_time;
        public int answer_p2;
        public string answer_p2_time;
        public int score_p2;
        public string score_time;
    }
    /*
    [Serializable]
    public class Question
    {
        public int match_id;
        public int question_id;
        public Answer answer_player1;
        public Answer answer_player2;
        public string score_time;
    }

    [Serializable]
    public class Answer
    {
        public string player_id;
        public int answer;
        public string question_time;
        public string answer_time;
        public int score;
    }
    
        [Serializable]
        public class Results_Data
        {
            public int match_id;
            public Question[] questions;
            public int total_score_player1;
            public int total_score_player2;
        }

        public static void Write(Results_Data results)
        {
            string jsonData = JsonUtility.ToJson(results, true);

            Debug.Log(jsonData);
        }
    */

    public static string Write(Question question)
    {
        string jsonData = JsonUtility.ToJson(question, true);

        Debug.Log(jsonData);

        File.WriteAllText(Path.Combine(Application.persistentDataPath, "question_data.json"), jsonData);

        return jsonData;
    }

    public static IEnumerator JSON_Sender(string URI, string jsonData)
    {
        using (UnityWebRequest webRequest = UnityWebRequest.Post(URI, jsonData, "application/json"))
        {
            yield return webRequest.SendWebRequest();

            if (webRequest.result != UnityWebRequest.Result.Success)
            {
                Debug.LogError(webRequest.error);
            }
            else
            {
                Debug.Log("Question data upload complete.");
            }
        }
    }
}
