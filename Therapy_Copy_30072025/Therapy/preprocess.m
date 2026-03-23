function preprocess(Family, new_EDA_fs)

filt_Family = Family;

for i = 1:size(Family, 2) % for each session

    figure; sgtitle(sprintf('%s', Family(i).ID))

    family_size = size(Family(i).contents.Data, 2);

    for j = 1:family_size % for each family member

        corrupted_idx = zeros(size(Family(i).contents.Data(j).EDA));
        corrupted_idx = logical(corrupted_idx);
    
        % EDA preprocessing
        [filt_Family(i).contents.Data(j).EDA, filt_Family(i).contents.Data(j).t, filt_Family(i).contents.fs_EDA] = filter_EDA(Family(i).contents.Data(j).EDA, Family(i).contents.Data(j).t, Family(i).contents.fs, new_EDA_fs);

         %% Exceptions

        if strcmp(Family(i).ID, "N001_S7") && strcmp(Family(i).contents.Data(j).ID, "I1")
            
            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;
        
        end
        
        if strcmp(Family(i).ID, "N001_S8") && strcmp(Family(i).contents.Data(j).ID, "A1")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 24*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 29*60*filt_Family(i).contents.fs_EDA;
            corrupted_idx_2 = filt_Family(i).contents.Data(j).t > 38*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 48*60*filt_Family(i).contents.fs_EDA;

            corrupted_idx = or(corrupted_idx, corrupted_idx_2);
        
        end

        if strcmp(Family(i).ID, "N001_S8") && (strcmp(Family(i).contents.Data(j).ID, "I1") || strcmp(Family(i).contents.Data(j).ID, "TD"))

             corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;
        
        end
        
        if strcmp(Family(i).ID, "N002_S3") && strcmp(Family(i).contents.Data(j).ID, "I2")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 12*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 39*60*filt_Family(i).contents.fs_EDA;
        
        end

        if strcmp(Family(i).ID, "N002_S4") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N002_S9") && strcmp(Family(i).contents.Data(j).ID, "A2")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 35*60*filt_Family(i).contents.fs_EDA;
        
        end

        if strcmp(Family(i).ID, "N002_S9") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t < 58*60*filt_Family(i).contents.fs_EDA;
        
        end

        if strcmp(Family(i).ID, "N003_S1") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N003_S2") && strcmp(Family(i).contents.Data(j).ID, "P3")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end
        
        if strcmp(Family(i).ID, "N003_S3") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

         if strcmp(Family(i).ID, "N003_S3") && strcmp(Family(i).contents.Data(j).ID, "A3")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 65*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N003_S4") && strcmp(Family(i).contents.Data(j).ID, "P3")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N003_S5") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N003_S9") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 67*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N006_S1") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N006_S3") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

         if strcmp(Family(i).ID, "N006_S4") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N006_S5") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 8*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 26*60*filt_Family(i).contents.fs_EDA;

            corrupted_idx_2 = filt_Family(i).contents.Data(j).t > 41*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 57*60*filt_Family(i).contents.fs_EDA;

            corrupted_idx_3 = filt_Family(i).contents.Data(j).t > 81*60*filt_Family(i).contents.fs_EDA;

            corrupted_idx = corrupted_idx | corrupted_idx_2 | corrupted_idx_3;

        end

        if strcmp(Family(i).ID, "N006_S7") && strcmp(Family(i).contents.Data(j).ID, "A6")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 49*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 58*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N006_S9") && strcmp(Family(i).contents.Data(j).ID, "A6")

            corrupted_idx = filt_Family(i).contents.Data(j).t < 35*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N010_S3") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N010_S3") && strcmp(Family(i).contents.Data(j).ID, "A10")

            corrupted_idx = filt_Family(i).contents.Data(j).t < 10*60*filt_Family(i).contents.fs_EDA;

            corrupted_idx_2 = filt_Family(i).contents.Data(j).t > 31*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 56*60*filt_Family(i).contents.fs_EDA;

            corrupted_idx_3 = filt_Family(i).contents.Data(j).t > 75*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 90*60*filt_Family(i).contents.fs_EDA;

            corrupted_idx = corrupted_idx | corrupted_idx_2 | corrupted_idx_3;

        end

        if strcmp(Family(i).ID, "N010_S4") && strcmp(Family(i).contents.Data(j).ID, "A10")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N010_S5") && (strcmp(Family(i).contents.Data(j).ID, "TD") || strcmp(Family(i).contents.Data(j).ID, "A10"))

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N010_S8") && strcmp(Family(i).contents.Data(j).ID, "P10")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N010_S8") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 80*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S1") && strcmp(Family(i).contents.Data(j).ID, "I12")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N012_S1") && strcmp(Family(i).contents.Data(j).ID, "TD")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 20*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S2") && strcmp(Family(i).contents.Data(j).ID, "I12")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N012_S2") && strcmp(Family(i).contents.Data(j).ID, "M12")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 42*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S3") && strcmp(Family(i).contents.Data(j).ID, "A12")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N012_S4") && (strcmp(Family(i).contents.Data(j).ID, "A12") || strcmp(Family(i).contents.Data(j).ID, "I12") || strcmp(Family(i).contents.Data(j).ID, "TD"))  

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N012_S4") && strcmp(Family(i).contents.Data(j).ID, "P12")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 18*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 24*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S5") && (strcmp(Family(i).contents.Data(j).ID, "I12") || strcmp(Family(i).contents.Data(j).ID, "TD"))  

             corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N012_S5") && strcmp(Family(i).contents.Data(j).ID, "A12")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 47*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 53*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S6") && (strcmp(Family(i).contents.Data(j).ID, "A12") || strcmp(Family(i).contents.Data(j).ID, "TD"))  

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

        if strcmp(Family(i).ID, "N012_S6") && strcmp(Family(i).contents.Data(j).ID, "M12")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 13*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S6") && strcmp(Family(i).contents.Data(j).ID, "I12")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 41*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S8") && strcmp(Family(i).contents.Data(j).ID, "A12")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 44*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 50*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S8") && strcmp(Family(i).contents.Data(j).ID, "M12")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 25*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N012_S8") && strcmp(Family(i).contents.Data(j).ID, "I12")

            corrupted_idx = filt_Family(i).contents.Data(j).t > 45*60*filt_Family(i).contents.fs_EDA;

        end

        if strcmp(Family(i).ID, "N014_S2") && strcmp(Family(i).contents.Data(j).ID, "A14")

            corrupted_idx = filt_Family(i).contents.Data(j).t >= 0;

        end

         if strcmp(Family(i).ID, "N019_S7") && strcmp(Family(i).contents.Data(j).ID, "A19")
             
             corrupted_idx = filt_Family(i).contents.Data(j).t > 89*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 90*60*filt_Family(i).contents.fs_EDA;
             
             corrupted_idx = filt_Family(i).contents.Data(j).t > 107*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 108*60*filt_Family(i).contents.fs_EDA;

         end

          if strcmp(Family(i).ID, "N019_S8") && strcmp(Family(i).contents.Data(j).ID, "A19")
             
            corrupted_idx = filt_Family(i).contents.Data(j).t < 11*60*filt_Family(i).contents.fs_EDA;
            
            corrupted_idx = filt_Family(i).contents.Data(j).t > 120*60*filt_Family(i).contents.fs_EDA;

          end


         if strcmp(Family(i).ID, "N021_S2") && strcmp(Family(i).contents.Data(j).ID, "P21")
             
             corrupted_idx = filt_Family(i).contents.Data(j).t > 34*60*filt_Family(i).contents.fs_EDA & filt_Family(i).contents.Data(j).t < 41*60*filt_Family(i).contents.fs_EDA;
            
         end


        % PLOT SIGNALS TO CHECK SIGNAL INTEGRITY

        subplot(family_size, 1, j); hold on; plot(Family(i).contents.Data(j).t, Family(i).contents.Data(j).EDA);
        plot(filt_Family(i).contents.Data(j).t, filt_Family(i).contents.Data(j).EDA); title(sprintf('%s', Family(i).contents.Data(j).ID));

        % Separate baseline from session data

       % [baseline_EDA, baseline_EDA_time, session_EDA, session_EDA_time] = split_baseline(filt_Family(i).contents.Data(j).EDA, filt_Family(i).contents.Data(j).t, filt_Family(i).contents.fs_EDA, filt_Family(i).contents.trigger_codes, filt_Family(i).contents.trigger_times);
        [baseline_EDA, baseline_EDA_corrupted_idx, baseline_EDA_time, session_EDA, session_EDA_corrupted_idx, session_EDA_time] = split_baseline(filt_Family(i).contents.Data(j).EDA, filt_Family(i).contents.Data(j).t, filt_Family(i).contents.fs_EDA, filt_Family(i).contents.trigger_codes, filt_Family(i).contents.trigger_times, corrupted_idx);

        filt_Family(i).contents.Data(j).baseline_EDA = baseline_EDA;
        filt_Family(i).contents.Data(j).baseline_EDA_corrupted_idx = baseline_EDA_corrupted_idx;
        filt_Family(i).contents.Data(j).baseline_EDA_time = baseline_EDA_time;
        filt_Family(i).contents.Data(j).session_EDA = session_EDA;
        filt_Family(i).contents.Data(j).session_EDA_corrupted_idx = session_EDA_corrupted_idx;
        filt_Family(i).contents.Data(j).session_EDA_time = session_EDA_time;

    end

    filt_Family(i).contents = rmfield(filt_Family(i).contents, 'fs');

end

if not(isfolder('Clean'))
    mkdir(fullfile('Clean'));
end

save(fullfile('Clean', sprintf('%s', filt_Family(1).ID(1:end-3))), 'filt_Family', '-v7.3')

end

function [filt_signal, new_time, new_fs] = filter_EDA(signal, time, fs, new_fs)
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

downsample_factor = fs/new_fs;

filt_signal = downsample(smooth_signal, downsample_factor);

new_time = downsample(time, downsample_factor);

new_fs = fs/downsample_factor;

end

function [baseline, baseline_corrupted_idx, baseline_time, session, session_corrupted_idx, session_time] = split_baseline(signal, time, fs, trigger_codes, trigger_times, corrupted_idx)
%% Split baseline from session data
%
% INPUTS:
% 
% signal = Entire time series
% time = Signal time points
% trigger_codes = Trigger identifiers
% trigger_times = Trigger timestamps
% corrupted_idx = Vector containing the identification of samples belonging
% to corrupted portions/artifacts
%
% OUTPUTS:
%
% baseline = Time series corresponding to baseline data
% baseline_corrupted_idx = Vector containing the identification of samples
% belonging to corrupted portions/artifacts during the baseline
% baseline_time = Time corresponding to baseline data
% session = Time series corresponding to session data
% session_corrupted_idx = Vector containing the identification of samples
% belonging to corrupted portions/artifacts during the session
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
baseline_corrupted_idx = corrupted_idx(baseline_idx);
baseline_time = linspace(0, length(baseline)/fs, length(baseline));

session = signal(signal_idx);
session_corrupted_idx = corrupted_idx(signal_idx);
session_time = linspace(0, length(session)/fs, length(session));
end