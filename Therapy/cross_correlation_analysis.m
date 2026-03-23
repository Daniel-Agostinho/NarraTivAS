function cross_correlation_analysis(Family, signal, win_size, overlap)
%% Cross-correlation analysis of dyads same session data
%
% INPUTS:
%
% Family = Structure with family data
% signal = signal to use for physiological synchrony analysis
% ('session_EDA', 'session_phasic', 'session_tonic')
% win_size = Size of window segments to consider for analysis (in seconds)
% overlap = Amount of window overlap to consider for analysis (between 0 and 1)
%%

n_sessions = size(Family, 2);

family_code = Family(1).ID(1:4);

for i = 1:n_sessions

    session_ID = Family(i).ID(end-1:end);
    
    n_members = size(Family(i).contents.Data, 2);
    
    n = 1;
    
    for j = 1:n_members - 1
    
        for k = j+1:n_members
        
            dyad_code = [Family(i).contents.Data(j).ID, '_', Family(i).contents.Data(k).ID];
            
            signal_member_1 = Family(i).contents.Data(j).(signal);
            signal_member_2 = Family(i).contents.Data(k).(signal);
            
            [cross_corr, mean_cross_corr, mean_pos_corr, mean_neg_corr, max_pos_corr, max_neg_corr, threshold_pos, threshold_neg, window_locs, window_time, high_sync_locs, counter_sync, norm_counter_sync, estimated_pval] = win_cross_correlation(signal_member_1, signal_member_2, win_size, overlap, Family(i).contents.fs_EDA, 100);
            
            Session(i).Dyad(n).xcorr = cross_corr;
            Session(i).Dyad(n).mean_xcorr = mean_cross_corr;
            Session(i).Dyad(n).mean_pos_corr = mean_pos_corr;
            Session(i).Dyad(n).mean_neg_corr = mean_neg_corr;
            Session(i).Dyad(n).max_pos_corr = max_pos_corr;
            Session(i).Dyad(n).max_neg_corr = max_neg_corr;
            Session(i).Dyad(n).threshold_pos = threshold_pos;
            Session(i).Dyad(n).threshold_neg = threshold_neg;
            Session(i).Dyad(n).window_locs = window_locs;
            Session(i).Dyad(n).window_time = window_time;
            Session(i).Dyad(n).high_sync_locs = high_sync_locs;
            Session(i).Dyad(n).counter_sync = counter_sync;
            Session(i).Dyad(n).norm_counter_sync = norm_counter_sync;
            Session(i).Dyad(n).pval = estimated_pval;
            Session(i).Dyad(n).ID = dyad_code;

            T = table(window_time', high_sync_locs', cross_corr', 'VariableNames', {'window_start', 'high_sync_locs', 'corr'});

            if not(isfolder('Results\Cross_Correlation'))

                mkdir(fullfile('Results\Cross_Correlation'));
            
            end

            writetable(T, fullfile('Results', 'Cross_Correlation', sprintf('%s_%s_%s.xls', family_code, session_ID, dyad_code)));

            clear T
            
            n = n + 1;
            
        end
    end
end

for i = 1:size(Session(1).Dyad, 2)

    Session(1).Dyad(i).xcorr(isnan(Session(1).Dyad(i).xcorr)) = [];
    Session(4).Dyad(i).xcorr(isnan(Session(4).Dyad(i).xcorr)) = [];
    %Session(7).Dyad(i).xcorr(isnan(Session(7).Dyad(i).xcorr)) = [];

    %[~, Stats_1_8(i).p, Stats_1_8(i).ci, Stats_1_8(i).stats] = ttest2(Session(1).Dyad(i).xcorr, Session(7).Dyad(i).xcorr);

    [~, Stats_1_4(i).p, Stats_1_4(i).ci, Stats_1_4(i).stats] = ttest2(Session(1).Dyad(i).xcorr, Session(4).Dyad(i).xcorr);

    %[~, Stats_4_8(i).p, Stats_4_8(i).ci, Stats_4_8(i).stats] = ttest2(Session(4).Dyad(i).xcorr, Session(7).Dyad(i).xcorr);

    %Stats_1_8(i).ID = Session(1).Dyad(i).ID;
    
    Stats_1_4(i).ID = Session(1).Dyad(i).ID;

    %Stats_4_8(i).ID = Session(1).Dyad(i).ID;
    
end

end

function r = cross_correlation(signal_1, signal_2)
%% Performs the cross-correlation calculation for two signals
% 
% INPUTS:
%
% signal_1/signal_2 = Vectors with signals 1 and 2
%
% OUTPUTS:
%
% r = Cross-correlation value
%%

signals_size = length(signal_1);

mean_signal_1 = mean(signal_1, "omitmissing");
mean_signal_2 = mean(signal_2, "omitmissing");

std_signal_1 = std(signal_1, "omitmissing");
std_signal_2 = std(signal_2, "omitmissing");

centered_signal_1 = signal_1 - mean_signal_1;
centered_signal_2 = signal_2 - mean_signal_2;

intermediate_calc = (centered_signal_1 .* centered_signal_2) / (std_signal_1 * std_signal_2);

r = sum(intermediate_calc)/signals_size;


end

function [cross_corr, mean_cross_corr, mean_pos_corr, mean_neg_corr, max_pos_corr, max_neg_corr, threshold_pos, threshold_neg, window_locs, window_time, high_sync_locs, counter_sync, norm_counter_sync, estimated_pval] = win_cross_correlation(signal_1, signal_2, win_size, overlap, fs, n_permutations)
%% Implement a windowed cross-correlation between two signals
%
% INPUTS:
%
% signal_1/signal_2 = Vectors with signals 1 and 2
% win_size = Size of window segments (in seconds)
% overlap = Amount of window overlap (between 0 and 1)
% fs = Signal's sampling frequency
% n_permutations = number of times the signal windows are randomly shuffled
% to estimate a p value
%%

win_size_samples = win_size * fs;
step_size = win_size_samples - overlap * win_size_samples;

size_subject_1 = length(signal_1);
size_subject_2 = length(signal_2);

crop_by = min(size_subject_1, size_subject_2);

signal_1 = signal_1(1:crop_by);
signal_2 = signal_2(1:crop_by);

n = 1;

cross_corr = [];
window_locs = [];
window_time = [];
high_sync_locs = [];

for i = 1:step_size:length(signal_1)

    if length(signal_1) >= (i + win_size_samples - 1) 
    
        win_signal_1(n, :) = signal_1(i:i + win_size_samples - 1);
        win_signal_2(n, :) = signal_2(i:i + win_size_samples - 1);
        
        cross_corr(n) = cross_correlation(win_signal_1(n, :), win_signal_2(n, :)); 

        window_locs(n) = i / fs; 
        
        n = n + 1;

    end
end

mean_cross_corr = mean(abs(cross_corr), "omitmissing");
mean_pos_corr = mean(cross_corr(cross_corr >= 0), "omitmissing");
std_pos_corr = std(cross_corr(cross_corr >= 0), "omitnan");
mean_neg_corr = mean(cross_corr(cross_corr < 0), "omitmissing");
std_neg_corr = std(cross_corr(cross_corr < 0), "omitnan");
max_pos_corr = max(cross_corr);
max_neg_corr = min(cross_corr);

% Surrogate analysis to calculate control cross-correlation

if ~isempty(cross_corr)

    n_win = length(cross_corr);  

    win_idxs = 1:1:n_win;

    win_combinations = combinations(win_idxs, win_idxs);
    win_combinations(win_combinations.win_idxs == win_combinations.win_idxs_1, :) = [];

    window_time = seconds(window_locs);
    window_time.Format = 'hh:mm:ss';

    threshold_pos = mean_pos_corr + std_pos_corr;
    threshold_neg = mean_neg_corr - std_neg_corr;

    high_sync_locs = zeros(size(cross_corr));
    
    counter = 0; counter_sync = 0; n_surrogates = 0;
    
    for k = 1:n_win:size(win_combinations, 1) - n_win + 1

        n_surrogates = n_surrogates + 1;
    
        control_cross_corr = NaN(1, n_win);
    
        surrogate_idxs = win_combinations.win_idxs_1(k:k + n_win - 1);

        surrogate_signal_2 = win_signal_2(surrogate_idxs, :);
    
        for j = 1:n_win
        
            control_cross_corr(j) = cross_correlation(win_signal_1(j, :), surrogate_signal_2(j, :));
        
        end
    
        mean_control_cross_corr = mean(abs(control_cross_corr), "omitmissing");
    
        if mean_control_cross_corr > mean_cross_corr
            
            counter = counter + 1;
    
        end
    
    end
    
    estimated_pval = counter/n_surrogates;

    %% Counter of high synchronization moments

    for l = 1:n_win
        if cross_corr(l) > threshold_pos || cross_corr(l) < threshold_neg
            
            counter_sync = counter_sync + 1;
        
            high_sync_locs(l) = 1;
        
        end
    end

    norm_counter_sync = counter_sync/n_win;

else

    estimated_pval = NaN;
    counter_sync = NaN;
    norm_counter_sync = NaN;
    threshold_pos = NaN;
    threshold_neg = NaN;

end

end