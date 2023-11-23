function preprocess(Subject, subject)

filt_Subject = Subject;

    for i = 1:3

        % Instantaneous Heart Rate

        if ~isempty(Subject.Run(i).HR)
            filt_Subject.Run(i).HR = filter_HR_EDA(Subject.Run(i).HR, Subject.Run(i).fBIOPAC);
        else 
            filt_Subject.Run(i).HR = [];
        end

        % Electrodermal Activity

        if ~isempty(subject.Run(i).EDA)
             filt_Subject.Run(i).EDA = filter_HR_EDA(Subject.Run(i).EDA, Subject.Run(i).fBIOPAC);
        else 
            filt_Subject.Run(i).EDA = [];
        end
        
    end

    Run = filt_Subject.Run;

    cd 'Clean'
    save(sprintf('%s', subject), 'Run', '-v7.3')
    cd 'C:\NarraTivAS'
   
end

function filt_signal = filter_HR_EDA(signal, fs)
%%  Smooth filtering for Instantaneous Heart Rate and Electrodermal Activity
%
% INPUTS:
%
% signal = Signal time-series
% fs = Signal sampling frequency
%
% OUTPUTS:
%
% filt_signal = Filtered signal

win_length = 2*fs;

filt_signal = moving_average(win_length, signal);

end