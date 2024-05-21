using System.Collections;
using System.Collections.Generic;
using System;
using UnityEngine;

public class ReadInputText : MonoBehaviour
{
    public static string server_IP = "192.168.1.66";
    public static int PORT_NO = 8888;

    public static string device_P1;
    public static string device_P2;

    public static string player1_ID;
    public static string player2_ID;

    public static string family_ID;

    public static string match_ID;

    public static string player1_name = "";
    public static string player2_name = "";

    public void On_IP_Field(string input)
    {
        server_IP = input;
        Debug.Log("IP do PC de Aquisição alterado: " + server_IP);
    }

    public void On_PORT_Field(string input)
    {
        PORT_NO = Int32.Parse(input);
        Debug.Log("Porta alterada: " + PORT_NO);
    }

    public void On_Device1_Field(string input)
    {
        device_P1 = input;
        Debug.Log("Dispositivo Jogador 1: " + device_P1);
    }

    public void On_Device2_Field(string input)
    {
        device_P2 = input;
        Debug.Log("Dispositivo Jogador 2: " + device_P2);
    }

    public void On_Player1_Field(string input)
    {
        player1_ID = input;
        Debug.Log(player1_ID);
    }

    public void On_Player2_Field(string input)
    {
        player2_ID = input;
        Debug.Log(player2_ID);
    }

    public void On_Family_Field(string input)
    {
        family_ID = input;
        Debug.Log(family_ID);
    }

    public void On_Match_Field(string input)
    {
        match_ID = input;
        Debug.Log(match_ID);
    }
}
