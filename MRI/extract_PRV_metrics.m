function extract_PRV_metrics(Subject)
%% Extraction of the PRV metrics, and grand averages calculation
%
% INPUTS:
%
% Subject = struct with all participants' data

Autobiographical_dif = struct([]);
Autobiographical_abs = struct([]);

Neutral_dif = struct([]);
Neutral_abs = struct([]);

for i = 1:size(Subject, 2)
    
    for j = 1:size(Subject(i).Run, 2)

        PPG.signal = Subject(i).Run(j).PPG;

        if ~isempty(PPG.signal)

            PPG.time = Subject(i).Run(j).t_PPG;
            PPG.fs = Subject(i).Run(j).fs_PPG;
    
            PRV.signal = Subject(i).Run(j).PRV;
            PRV.time = Subject(i).Run(j).t_PRV;
            PRV.fs = Subject(i).Run(j).fs_PRV;

            events = Subject(i).Run(j).Trig;
    
            Autobiographical_idx = find(events == 1);
            Autobiographical_trigs = Subject(i).Run(j).trigLocs(Autobiographical_idx);

            Neutral_idx = find(events == 4);
            Neutral_trigs = Subject(i).Run(j).trigLocs(Neutral_idx);
    
            % Autobiographical events
    
            [AB_dif, AB_abs] = PRV_features(PPG, PRV, Autobiographical_trigs);
            Autobiographical_dif = [Autobiographical_dif, AB_dif];
            Autobiographical_abs = [Autobiographical_abs, AB_abs];
    
            % Neutral events
            
            [N_dif, N_abs] = PRV_features(PPG, PRV, Neutral_trigs);
            Neutral_dif = [Neutral_dif, N_dif];
            Neutral_abs = [Neutral_abs, N_abs];
    
            clear AB N
        
        end
   
    end

    dependent_vars = fieldnames(Autobiographical_abs);

    for l = 1:length(dependent_vars)
    
        AB_dif_total(i).(dependent_vars{l}) = mean([Autobiographical_dif(:).(dependent_vars{l})], "omitmissing"); % struct with averages of each subject for each dependent variable
        AB_abs_total(i).(dependent_vars{l}) = mean([Autobiographical_abs(:).(dependent_vars{l})], "omitmissing"); % struct with averages of each subject for each dependent variable

        N_dif_total(i).(dependent_vars{l}) = mean([Neutral_dif(:).(dependent_vars{l})], "omitmissing"); % struct with averages of each subject for each dependent variable
        N_abs_total(i).(dependent_vars{l}) = mean([Neutral_abs(:).(dependent_vars{l})], "omitmissing"); % struct with averages of each subject for each dependent variable
    
    end

end

for m = 1:length(dependent_vars)

    Grand_Average_AB_dif(1).(dependent_vars{m}) = mean([AB_dif_total(:).(dependent_vars{m})], "omitmissing");
    Grand_Average_AB_dif(2).(dependent_vars{m}) = sem([AB_dif_total(:).(dependent_vars{m})]);

    Grand_Average_AB_abs(1).(dependent_vars{m}) = mean([AB_abs_total(:).(dependent_vars{m})], "omitmissing");
    Grand_Average_AB_abs(2).(dependent_vars{m}) = sem([AB_abs_total(:).(dependent_vars{m})]);

    Grand_Average_N_dif(1).(dependent_vars{m}) = mean([N_dif_total(:).(dependent_vars{m})], "omitmissing");
    Grand_Average_N_dif(2).(dependent_vars{m}) = sem([N_dif_total(:).(dependent_vars{m})]);

    Grand_Average_N_abs(1).(dependent_vars{m}) = mean([N_abs_total(:).(dependent_vars{m})], "omitmissing");
    Grand_Average_N_abs(2).(dependent_vars{m}) = sem([N_abs_total(:).(dependent_vars{m})]);
end

end

function [Condition_dif, Condition_abs] = PRV_features(PPG, PRV, condition_markers)
%% Segmentation and extraction of PRV metrics from the PRV
%
% INPUTS:
%
% PPG = PPG structure with signal, time-vector and sampling frequency
% PRV = PRV structure with signal, time-vector and sampling frequency
% condition_markers = time-stamps of the condition under analysis
%
% OUTPUTS:
%
% Condition = structure containing PRV features for the input condition

n = 1;

Condition_dif = [];
Condition_abs = [];

for i = 1:length(condition_markers)
    
    event_onset = condition_markers(i);
    event_duration = 20;

    baseline_onset = event_onset - 19;
    baseline_duration = 20;

    % Signal segmentation

    [PPG_event_segment, PPG_event_time] = segment(PPG.signal, PPG.time, event_onset, event_duration);
    [PPG_baseline_segment, PPG_baseline_time] = segment(PPG.signal, PPG.time, baseline_onset, baseline_duration);

    [PRV_event_segment, ~] = segment(PRV.signal, PRV.time, event_onset, event_duration);
    [PRV_baseline_segment, ~] = segment(PRV.signal, PRV.time, baseline_onset, baseline_duration);

    if ~isempty(PPG_baseline_time)

        baseline_size = PPG_baseline_time(end) - PPG_baseline_time(1); % control
        % baseline size for cases where the signal was lost, if it is smaller
        % than 5 seconds, the event is discarded, since there is no sufficient
        % data to extract reliable metrics

    end
    
    if ~isempty(PPG_event_segment) && ~isempty(PPG_baseline_segment) && baseline_size >= 5

        %% TIME DOMAIN ANALYSIS
    
        % Detect peaks 
        
        win_size = 5;
    
        PPG_event.signal = PPG_event_segment;
        PPG_event.time = PPG_event_time;
        PPG_event.fs = PPG.fs;
    
        PPG_baseline.signal = PPG_baseline_segment;
        PPG_baseline.time = PPG_baseline_time;
        PPG_baseline.fs = PPG.fs;
        
        event_peakLocs = PPG_Peak_Detection(PPG_event, win_size);
        baseline_peakLocs =  PPG_Peak_Detection(PPG_baseline, win_size);
    
        % PRV Time Domain feature extraction
    
        Event_Time_Domain = HRV_time_domain(event_peakLocs);
        Baseline_Time_Domain = HRV_time_domain(baseline_peakLocs);
    
        % Normalization
    
        flds_time = fieldnames(Event_Time_Domain);
    
        for j = 1:length(flds_time)
        
            Condition_dif(n).(flds_time{j}) = normalize_feature(Event_Time_Domain.(flds_time{j}), Baseline_Time_Domain.(flds_time{j}));
            Condition_abs(n).(flds_time{j}) = Event_Time_Domain.(flds_time{j});
        
        end
    
        %% FREQUENCY DOMAIN ANALYSIS
    
        Event_Frequency_Domain = HRV_frequency_domain(PRV_event_segment, PRV.fs);
        Baseline_Frequency_Domain = HRV_frequency_domain(PRV_baseline_segment, PRV.fs);
    
        % Normalization
    
        flds_freq = fieldnames(Event_Frequency_Domain);
    
        for j = 1:length(flds_freq)
        
            Condition_dif(n).(flds_freq{j}) = normalize_feature(Event_Frequency_Domain.(flds_freq{j}), Baseline_Frequency_Domain.(flds_freq{j}));
            Condition_abs(n).(flds_freq{j}) = Event_Frequency_Domain.(flds_freq{j});
        
        end

        n = n + 1;

    end

end

end

function norm_value = normalize_feature(event_value, baseline_value)
%% Normalization of feature values with respect to baseline
%
% INPUTS:
%
% event_value = value of the feature during the interest event
% baseline_value = value of the feature during the considered baseline
%
% OUTPUTS:
%
% norm_value = normalized value

norm_value = event_value - baseline_value;

end

function std_error = sem(data)

    sample_size = length(data);

    std_error = std(data)/sqrt(sample_size);

end