function preprocess(Family)

filt_Family = Family;

for i = 1:size(Family, 2) % for each session

    figure; sgtitle(sprintf('%s', Family(i).ID))

    family_size = size(Family(i).contents.Data, 2);

    for j = 1:family_size % for each family member

        corrupted_idx = zeros(size(Family(i).contents.Data(j).EDA));
        corrupted_idx = logical(corrupted_idx);
    
        % EDA preprocessing
        [filt_Family(i).contents.Data(j).EDA, filt_Family(i).contents.Data(j).t, filt_Family(i).contents.fs_EDA] = filter_EDA(Family(i).contents.Data(j).EDA, Family(i).contents.Data(j).t, Family(i).contents.fs);

         %% Exceptions

        if strcmp(Family(i).ID, "N001_S1") && strcmp(Family(i).contents.Data(j).ID, "I")
            
            corrupted_idx = filt_Family(i).contents.Data(j).t > 2000;
        
        end

        if strcmp(Family(i).ID, "N001_S2") && strcmp(Family(i).contents.Data(j).ID, "I")
            
            corrupted_idx = filt_Family(i).contents.Data(j).t > 1800;
        
        end

        if strcmp(Family(i).ID, "N001_S7") && strcmp(Family(i).contents.Data(j).ID, "I1")
            
            corrupted_idx = 1:length(filt_Family(i).contents.Data(j).t);
        
        end

        filt_Family(i).contents.Data(j).EDA(corrupted_idx) = NaN;

        % PLOT SIGNALS TO CHECK SIGNAL INTEGRITY

        subplot(family_size, 1, j); hold on; plot(Family(i).contents.Data(j).t, Family(i).contents.Data(j).EDA);
        plot(filt_Family(i).contents.Data(j).t, filt_Family(i).contents.Data(j).EDA); title(sprintf('%s', Family(i).contents.Data(j).ID));

        % Separate baseline from session data

        [baseline_EDA, baseline_EDA_time, session_EDA, session_EDA_time] = split_baseline(filt_Family(i).contents.Data(j).EDA, filt_Family(i).contents.Data(j).t, filt_Family(i).contents.fs_EDA, filt_Family(i).contents.trigger_codes, filt_Family(i).contents.trigger_times);

        filt_Family(i).contents.Data(j).baseline_EDA = baseline_EDA;
        filt_Family(i).contents.Data(j).baseline_EDA_time = baseline_EDA_time;
        filt_Family(i).contents.Data(j).session_EDA = session_EDA;
        filt_Family(i).contents.Data(j).session_EDA_time = session_EDA_time;

    end

    filt_Family(i).contents = rmfield(filt_Family(i).contents, 'fs');

end

if not(isfolder('Clean'))
    mkdir(fullfile('Clean'));
end

save(fullfile('Clean', sprintf('%s', filt_Family(1).ID(1:end-3))), 'filt_Family', '-v7.3')

end

function [filt_signal, new_time, new_fs] = filter_EDA(signal, time, fs)
%%  Smooth filtering and downsampling for Electrodermal Activity
%
% INPUTS:
%
% signal = Signal time-series
% time = Time vector
% fs = Signal sampling frequency
%
% OUTPUTS:
%
% filt_signal = Filtered signal
% new_time = New time vector (after downsampling)

win_length = 2*fs;

smooth_signal = moving_average(win_length, signal);

if fs == 10
    downsample_factor = 10;
elseif fs == 1000
    downsample_factor = 100;
end

filt_signal = downsample(smooth_signal, downsample_factor);

new_time = downsample(time, downsample_factor);

new_fs = fs/downsample_factor;

end

function [baseline, baseline_time, session, session_time] = split_baseline(signal, time, fs, trigger_codes, trigger_times)
%% Split baseline from session data
%
% INPUTS:
% 
% signal = Entire time series
% time = Signal time points
% trigger_codes = Trigger identifiers
% trigger_times = Trigger timestamps
%
% OUTPUTS:
%
% baseline = Time series corresponding to baseline data
% baseline_time = Time corresponding to baseline data
% session = Time series corresponding to session data
% session_time = Time corresponding to session data

baseline = [];

% Find trigger '0'
trig_0_idx = strcmp(trigger_codes, '0');

% Find trigger '1'
trig_1_idx = strcmp(trigger_codes, '1');

% Find trigger 'c' (first sessions of family N001 have a 'c' instead of a '1' to
% mark the beggining of the session)
trig_c_idx = strcmp(trigger_codes, 'c');

if any(trig_c_idx)

    trig_c_idx = find(trig_c_idx);
    session_start_idx = trig_c_idx(end);
    baseline_start_idx = trig_1_idx;

elseif any(trig_0_idx)
    
    trig_1_idx = find(trig_1_idx);
    session_start_idx = trig_1_idx(1);
    baseline_start_idx = trig_0_idx;

else

    session_start_idx = 1;
    baseline_start_idx = 1;

end

baseline_dur = trigger_times(session_start_idx) - trigger_times(baseline_start_idx);
baseline_dur = seconds(baseline_dur);

baseline_idx = time < baseline_dur;
signal_idx = time >= baseline_dur;

baseline = signal(baseline_idx);
baseline_time = linspace(0, length(baseline)/fs, length(baseline));

session = signal(signal_idx);
session_time = linspace(0, length(session)/fs, length(session));
end