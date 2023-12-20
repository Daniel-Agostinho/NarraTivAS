function HR_analysis(Subject)
%% Analysis of the HR metric
%
% INPUTS:
%
% Subject = struct with all participants' data

n_AB = 0; % counter for number of autobiographical events
n_N = 0; % counter for number of neutral events

T =  table('RowNames', {'Autobiographical'; 'Neutral'});

for i = 1:size(Subject, 2)

    AB_meanHR = [];
    AB_meanHR_baseline = [];

    N_meanHR = [];
    N_meanHR_baseline = [];

    for j = 1:size(Subject(i).Run, 2)

            events = Subject(i).Run(j).Trig;

            AB_events = find(events == 1);
            N_events = find(events == 4);

            seg_size = 20*Subject(i).Run(j).fBIOPAC;

            AB_eventLocs = Subject(i).Run(j).trigSamples(AB_events);
            AB_baseline_eventLocs = AB_eventLocs - seg_size;

            N_eventLocs = Subject(i).Run(j).trigSamples(N_events);
            N_baseline_eventLocs = N_eventLocs - seg_size;

            segments_AB = segment(Subject(i).Run(j).HR, AB_eventLocs, seg_size);
            segments_baseline_AB = segment(Subject(i).Run(j).HR, AB_baseline_eventLocs, seg_size);

            segments_N = segment(Subject(i).Run(j).HR, N_eventLocs, seg_size);
            segments_baseline_N = segment(Subject(i).Run(j).HR, N_baseline_eventLocs, seg_size);

            mean_segments_AB = mean(segments_AB, 2);
            mean_baseline_AB = mean(segments_baseline_AB, 2);

            mean_segments_N = mean(segments_N, 2);
            mean_baseline_N = mean(segments_baseline_N, 2);
            
            AB_meanHR = [AB_meanHR; mean_segments_AB];
            AB_meanHR_baseline = [AB_meanHR_baseline; mean_baseline_AB];

            N_meanHR = [N_meanHR; mean_segments_N];
            N_meanHR_baseline = [N_meanHR_baseline; mean_baseline_N];

            n_AB = n_AB + length(AB_meanHR);
            n_N = n_N + length(N_meanHR);

    end
        
    dif_meanHR_AB = AB_meanHR - AB_meanHR_baseline;
    dif_meanHR_N = N_meanHR - N_meanHR_baseline;

    mean_AB(i) = mean(AB_meanHR, "omitmissing"); % vector with averages of each subject
    mean_N(i) = mean(N_meanHR, "omitmissing"); % vector with averages of each subject

    mean_dif_HR_AB(i) = mean(dif_meanHR_AB, "omitmissing"); % vector with averages of each subject
    mean_dif_HR_N(i) = mean(dif_meanHR_N, "omitmissing"); % vector with averages of each subject

end

Grand_Average_AB = mean(mean_AB);
Grand_Average_N = mean(mean_N);

Grand_Average_dif_AB = mean(mean_dif_HR_AB);
Grand_Average_dif_N = mean(mean_dif_HR_N);

sem_AB = sem(mean_AB);
sem_N = sem(mean_N);

sem_dif_AB = sem(mean_dif_HR_AB);
sem_dif_N = sem(mean_dif_HR_N);

T.Num_Respostas(1) = n_AB;
T.Num_Respostas(2) = n_N;

T.Grand_Average(1) = Grand_Average_AB;
T.Grand_Average(2) = Grand_Average_N;

T.SEM(1) = sem_AB;
T.SEM(2) = sem_N;

T.Grand_Average_dif(1) = Grand_Average_dif_AB;
T.Grand_Average_dif(2) = Grand_Average_dif_N;

T.SEM_dif(1) = sem_dif_AB;
T.SEM_dif(2) = sem_dif_N;

end

function std_error = sem(data)

    sample_size = length(data);

    std_error = std(data)/sqrt(sample_size);

end

function [segments] = segment(signal, eventLocs, s)
%% SIGNAL SEGMENTATION 
%
% s = desired segment size (in samples)
%
%%

segments = NaN(length(eventLocs), s);
if ~isempty(signal) && sum(isnan(eventLocs)) ~= length(eventLocs)
    for i = 1:length(eventLocs)
        if eventLocs(i)+(s-1) <= length(signal)
            segments(i,:) = signal(eventLocs(i):eventLocs(i)+(s-1));
        end
    end
end
end