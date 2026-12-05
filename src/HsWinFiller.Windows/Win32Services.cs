using System.Diagnostics;
using System.Runtime.InteropServices;
using System.Text;
using HsWinFiller.Core;
using static HsWinFiller.Windows.NativeMethods;

namespace HsWinFiller.Windows;

/// <summary>
/// Mausklicks an absoluten Bildschirmpositionen. Die Koordinaten in alten .fil-Scripts stammen aus der
/// DPI-unaware VB6-Anwendung (bei 150 % Skalierung also 1/1,5 der echten Pixel); sie werden daher
/// mit dem System-DPI-Faktor in echte Pixel umgerechnet.
/// </summary>
public sealed class Win32Mouse : IMouse
{
    public static double Scale => GetDpiForSystem() / 96.0;

    /// <summary>Aktuelle Mausposition im Koordinatensystem der Scripts (Befehle M/m).</summary>
    public static (int X, int Y) GetScriptPosition()
    {
        GetCursorPos(out var p);
        return ((int)Math.Round(p.X / Scale), (int)Math.Round(p.Y / Scale));
    }

    public async Task ClickAsync(int x, int y, bool doubleClick, CancellationToken ct)
    {
        SetCursorPos((int)Math.Round(x * Scale), (int)Math.Round(y * Scale));
        Click();
        if (doubleClick)
        {
            await Task.Delay(100, ct);
            Click();
        }
        await Task.Delay(10, ct);
    }

    private static void Click()
    {
        var down = new INPUT { type = INPUT_MOUSE, u = { mi = new MOUSEINPUT { dwFlags = MOUSEEVENTF_LEFTDOWN } } };
        var up = new INPUT { type = INPUT_MOUSE, u = { mi = new MOUSEINPUT { dwFlags = MOUSEEVENTF_LEFTUP } } };
        SendInput(2, [down, up], Marshal.SizeOf<INPUT>());
    }
}

public sealed class Win32WindowService : IWindowService
{
    private static readonly uint OwnPid = (uint)Environment.ProcessId;

    public string? FindWindow(string title, bool exact)
    {
        if (title == "") return null;
        string? found = null;
        EnumWindows((hWnd, _) =>
        {
            var text = TitleOf(hWnd);
            if (text == null) return true;
            GetWindowThreadProcessId(hWnd, out var pid);
            if (pid == OwnPid) return true;   // eigenes Fenster nie treffen
            bool hit = exact ? text == title : text.Contains(title, StringComparison.OrdinalIgnoreCase);
            if (!hit) return true;
            found = text;
            return false;
        }, 0);
        return found;
    }

    public bool Activate(string fullTitle)
    {
        nint target = 0;
        EnumWindows((hWnd, _) =>
        {
            if (TitleOf(hWnd) != fullTitle) return true;
            GetWindowThreadProcessId(hWnd, out var pid);
            if (pid == OwnPid) return true;
            target = hWnd;
            return false;
        }, 0);
        if (target == 0) return false;

        if (IsIconic(target)) ShowWindow(target, SW_RESTORE);
        // Windows erlaubt SetForegroundWindow nur dem Vordergrund-Thread: Eingabe kurz verbinden
        var foreThread = GetWindowThreadProcessId(GetForegroundWindow(), out _);
        var thisThread = GetCurrentThreadId();
        bool attached = foreThread != thisThread && AttachThreadInput(thisThread, foreThread, true);
        try { return SetForegroundWindow(target); }
        finally { if (attached) AttachThreadInput(thisThread, foreThread, false); }
    }

    /// <summary>Titel des Vordergrundfensters; null, wenn es zu HS-Winfiller+ gehört oder keinen Titel hat.</summary>
    public static string? ForegroundTitle()
    {
        var hWnd = GetForegroundWindow();
        if (hWnd == 0) return null;
        GetWindowThreadProcessId(hWnd, out var pid);
        return pid == OwnPid ? null : TitleOf(hWnd);
    }

    private static string? TitleOf(nint hWnd)
    {
        if (!IsWindowVisible(hWnd)) return null;
        int len = GetWindowTextLengthW(hWnd);
        if (len == 0) return null;
        var sb = new StringBuilder(len + 1);
        GetWindowTextW(hWnd, sb, sb.Capacity);
        return sb.ToString();
    }
}

public sealed class ProcessLauncher : IProcessLauncher
{
    public void Start(string commandLine)
    {
        // wie VB6 Shell: "programm.exe argumente"
        commandLine = commandLine.Trim();
        string file = commandLine, args = "";
        if (commandLine.StartsWith('"'))
        {
            int end = commandLine.IndexOf('"', 1);
            if (end > 0) { file = commandLine[1..end]; args = commandLine[(end + 1)..].Trim(); }
        }
        else
        {
            int space = commandLine.IndexOf(' ');
            if (space > 0) { file = commandLine[..space]; args = commandLine[(space + 1)..]; }
        }
        Process.Start(new ProcessStartInfo(file, args) { UseShellExecute = true });
    }
}
