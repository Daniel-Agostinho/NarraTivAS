using System;
using UnityEngine;

public class JSON_Writer
{
    [Serializable]
    public class Question
    {
        public int question_id;
        public Answer answer_player1;
        public Answer answer_player2;
        public DateTime score_time;
    }

    [Serializable]
    public class Answer
    {
        public string player_id;
        public int answer;
        public DateTime question_time;
        public DateTime answer_time;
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
}
