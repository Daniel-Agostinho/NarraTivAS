%% Organization of EDA data
%
% Run in the Command Window by calling the function (i.e. 'organize_EDA.m')

EDA_files = dir('EDA_Results');
EDA_files([EDA_files.isdir]) = [];
EDA_files(contains({EDA_files.name}, "batchmode_protocol")) = [];

IDs = extractBefore({EDA_files(:).name}, "_RUN");
IDs = unique(IDs);

session_ID = extractBetween({EDA_files(:).name}, "_", "_era");
session_ID = unique(session_ID);

n_AB = 0; % counter for number of autobiographical events
n_N = 0; % counter for number of neutral events

total_nSCR_AB = 0; % counter for total number of SCRs of autobiographical 
% events
total_nSCR_N = 0; % counter for total number of SCRs of neutral events

T =  table('RowNames', {'Autobiographical'; 'Neutral'});

for i = 1:length(IDs)

    AB_nSCR = [];
    AB_nSCR_baseline = [];

    N_nSCR = [];
    N_nSCR_baseline = [];

    for j = 1:length(session_ID)

        pat = strcat(IDs(i), '_', session_ID(j));

        file_idx = contains({EDA_files(:).name}, pat);

        if sum(file_idx ~= 0)
            EDA = load(fullfile('EDA_Results', EDA_files(file_idx).name));

            events = EDA.results.Event.nid;

            AB_events = find(events == 1);
            AB_baseline = AB_events - 1; 

            N_events = find(events == 4);
            N_baseline = N_events - 1;

            AB_nSCR = [AB_nSCR, EDA.results.CDA.nSCR(AB_events)];
            AB_nSCR_baseline = [AB_nSCR_baseline, EDA.results.CDA.nSCR(AB_baseline)];

            N_nSCR = [N_nSCR, EDA.results.CDA.nSCR(N_events)];
            N_nSCR_baseline = [N_nSCR_baseline, EDA.results.CDA.nSCR(N_baseline)];

            n_AB = n_AB + length(AB_nSCR);
            n_N = n_N + length(N_nSCR);

            total_nSCR_AB = total_nSCR_AB + sum(AB_nSCR);
            total_nSCR_N = total_nSCR_N + sum(N_nSCR);
        
        end

    end
       
    dif_nSCR_AB = AB_nSCR - AB_nSCR_baseline;
    dif_nSCR_N = N_nSCR - N_nSCR_baseline;

    mean_AB(i) = mean(AB_nSCR); % vector with averages of each subject 
    mean_N(i) = mean(N_nSCR); % vector with averages of each subject

    mean_dif_nSCR_AB(i) = mean(dif_nSCR_AB); % vector with averages of each subject
    mean_dif_nSCR_N(i) = mean(dif_nSCR_N); % vector with averages of each subject

end

    Grand_Average_AB = mean(mean_AB);
    Grand_Average_N = mean(mean_N);

    Grand_Average_dif_AB = mean(mean_dif_nSCR_AB);
    Grand_Average_dif_N = mean(mean_dif_nSCR_N);

    sem_AB = sem(mean_AB);
    sem_N = sem(mean_N);

    sem_dif_AB = sem(mean_dif_nSCR_AB);
    sem_dif_N = sem(mean_dif_nSCR_N);

    T.Num_Respostas(1) = n_AB;
    T.Num_Respostas(2) = n_N;

    T.Total_nSCR(1) = total_nSCR_AB;
    T.Total_nSCR(2) = total_nSCR_N;

    T.Grand_Average(1) = Grand_Average_AB;
    T.Grand_Average(2) = Grand_Average_N;

    T.SEM(1) = sem_AB;
    T.SEM(2) = sem_N;

    T.Grand_Average_dif(1) = Grand_Average_dif_AB;
    T.Grand_Average_dif(2) = Grand_Average_dif_N;

    T.SEM_dif(1) = sem_dif_AB;
    T.SEM_dif(2) = sem_dif_N;

function std_error = sem(data)

    sample_size = length(data);

    std_error = std(data)/sqrt(sample_size);

end