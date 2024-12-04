function preprocess(Subject, subject)

filt_Subject = Subject;
filt_Subject.Run = rmfield(filt_Subject.Run, {'tSIEMENS', 'fSIEMENS'});

    for i = 1:3

        % Instantaneous Heart Rate

        if ~isempty(Subject.Run(i).HR)
            filt_Subject.Run(i).HR = filter_HR_EDA(Subject.Run(i).HR, Subject.Run(i).fBIOPAC);
        else 
            filt_Subject.Run(i).HR = [];
        end

        % Electrodermal Activity

        if ~isempty(Subject.Run(i).EDA)
             filt_Subject.Run(i).EDA = filter_HR_EDA(Subject.Run(i).EDA, Subject.Run(i).fBIOPAC);
        else 
            filt_Subject.Run(i).EDA = [];
        end

        % Respiration

        if ~isempty(filt_Subject.Run(i).RESP)

            new_fs_RESP = 8; % downsample RESP signal to 8Hz
    
            [filt_Subject.Run(i).RESP, filt_Subject.Run(i).t_RESP] = filter_RESP(Subject.Run(i).RESP, Subject.Run(i).tSIEMENS, 1, Subject.Run(i).fSIEMENS, new_fs_RESP);

            filt_Subject.Run(i).fs_RESP = new_fs_RESP;
        
        else

            filt_Subject.Run(i).t_RESP = [];

            filt_Subject.Run(i).fs_RESP = NaN;

        end

        % Photoplethysmogram

        if ~isempty(filt_Subject.Run(i).PPG)

            new_fs_PPG = 36; % downsample PPG signal to 36Hz
    
            [filt_Subject.Run(i).PPG, filt_Subject.Run(i).t_PPG] = filter_PPG(Subject.Run(i).PPG, Subject.Run(i).tSIEMENS, 0.5, 20, Subject.Run(i).fSIEMENS, new_fs_PPG);

            filt_Subject.Run(i).fs_PPG = new_fs_PPG;

        else
            
            filt_Subject.Run(i).t_PPG = [];

            filt_Subject.Run(i).fs_PPG = NaN;

        end
            
        % PLOT SIGNALS TO CHECK SIGNAL INTEGRITY

        figure; sgtitle(sprintf('%s, Run %d', subject, i))
        ax1 = subplot(211); plot(Subject.Run(i).tSIEMENS, Subject.Run(i).RESP); title('Respiration');
        ax2 = subplot(212); plot(filt_Subject.Run(i).t_RESP, filt_Subject.Run(i).RESP); title('Filtered Respiration');
        linkaxes([ax1 ax2], 'xy')
    
        figure; sgtitle(sprintf('%s, Run %d', subject, i))
        ax3 = subplot(211); plot(Subject.Run(i).tSIEMENS, Subject.Run(i).PPG); title('PPG');
        ax4 = subplot(212); plot(filt_Subject.Run(i).t_PPG, filt_Subject.Run(i).PPG); title('Filtered PPG');
        linkaxes([ax3 ax4], 'xy')
        
    end

    Run = filt_Subject.Run;

    if not(isfolder('Clean'))
        mkdir(fullfile('Clean'));
    end

    save(fullfile('Clean', sprintf('%s', subject)), 'Run', '-v7.3')
   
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