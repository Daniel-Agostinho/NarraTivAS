using UnityEngine;
using System;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Text;

public class Communication
{
    static Socket clientSocket;

    public static string success_message;

    public static void CreateSocket()
    {
        try
        {
            // Socket creation
            clientSocket = new Socket(AddressFamily.InterNetwork, SocketType.Stream, ProtocolType.Tcp);

            try
            {
                clientSocket.Connect(ReadInputText.server_IP, ReadInputText.PORT_NO);

                SettingsManager.communication_status = "socket_created";
                Console.WriteLine("Socket connected to -> {0}", clientSocket.RemoteEndPoint.ToString());
            }
            catch (ArgumentNullException ane)
            {
                SettingsManager.communication_status = "socket_fail";
                Console.WriteLine("ArgumentNullException : {0}", ane.ToString());
            }
            catch (SocketException se)
            {
                SettingsManager.communication_status = "socket_fail";
                Console.WriteLine("SocketException : {0}", se.ToString());
            }
            catch (Exception e)
            {
                SettingsManager.communication_status = "socket_fail";
                Console.WriteLine("Unexpected exception : {0}", e.ToString());
            }
        }
        catch (Exception e)
        {
            SettingsManager.communication_status = "socket_fail";
            Console.WriteLine(e.ToString());
        }
    }

    public static void SendTriggers(string message)
    {
        byte[] messageSent = Encoding.ASCII.GetBytes(message);
        clientSocket.Send(messageSent);
    }

    public static string ReceiveMessage()
    {
        success_message = "Fail";

        int n_attempts = 5;

        while (n_attempts > 0 & success_message.Equals("Fail"))
        {
            try
            {
                byte[] messageReceived = new byte[1024];

                int byteReceived = clientSocket.Receive(messageReceived);

                success_message = Encoding.ASCII.GetString(messageReceived, 0, byteReceived);
            }
            catch (ArgumentNullException ane)
            {
                if (n_attempts == 1)
                {
                    return success_message;
                }

                Console.WriteLine("ArgumentNullException : {0}", ane.ToString());
            }
            catch (SocketException se)
            {
                if (n_attempts == 1)
                {
                    return success_message;
                }

                Console.WriteLine("SocketException : {0}", se.ToString());
            }
            catch (Exception e)
            {
                if (n_attempts == 1)
                {
                    return success_message;
                }

                Console.WriteLine("Unexpected exception : {0}", e.ToString());
            }

            n_attempts -= 1;
            Debug.Log("Attempt number " + n_attempts + ": " + success_message);
        }

        return success_message;
    }

    public static void CloseSocket()
    {
        clientSocket.Shutdown(SocketShutdown.Both);
        clientSocket.Close();
    }
}
