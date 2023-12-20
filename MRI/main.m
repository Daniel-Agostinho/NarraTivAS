%% Data Import
close all; clear; clc
% test
path = 'Data';
files = dir(path);
subjects = {files(3:end).name}; %DS: 3 corresponde às 3 pastas mães que o código deve excluir

visit = 'pre'; % change as needed {'pre or 'pos'}

for i = 1:length(subjects) %DS: size - tamanho dos sujeitos a correr no código
    importData(subjects{i}, visit);
end

%% Load Subjects

data_folder = 'Clean'; % change here as needed {'Raw' or 'Clean'}
files = dir(fullfile(data_folder, '*.mat'));
for i = 1:size(files)
    Subject(i) = load(fullfile(data_folder, files(i).name));
end

%% Display Raw Data

for i = 1:size(Subject,2)
    dispData(Subject(i));
end

%% Preprocessing

path = 'Data';
files = dir(path);
subjects = {files(3:end).name}; %DS: 3 corresponde às 3 pastas mães que o código deve excluir

for i = 1:size(Subject, 2)
    preprocess(Subject(i), subjects{i});
end

%% Display Clean Data

for i = 1:size(Subject,2)
    
    disp_clean_data(Subject(i));

end

%% Add baseline triggers

for i = 1:size(Subject, 2)

    for j = 1:size(Subject(i).Run, 2)

        if ~isempty(Subject(i).Run(j).Trig)

            original_trig_ids = Subject(i).Run(j).Trig;
    
            original_trig_locs = Subject(i).Run(j).trigLocs;
        
            original_trig_samples = Subject(i).Run(j).trigSamples;

            fs = Subject(i).Run(j).fBIOPAC;

            [Subject(i).Run(j).Trig, Subject(i).Run(j).trigLocs, Subject(i).Run(j).trigSamples] = gen_baseline_trigs(original_trig_ids, original_trig_locs, original_trig_samples, fs);

        end
    
    end

    Run = Subject(i).Run;

    save(fullfile('Clean', sprintf('%s', Run(1).ID)), 'Run', '-v7.3')

end

%% Add baseline Trigger location in samples

for i = 1:size(Subject, 2)

    for j = 1:size(Subject(i).Run, 2)

        if ~isempty(Subject(i).Run(j).Trig)
        
            original_trig_samples = Subject(i).Run(j).trigSamples;

            fs = Subject(i).Run(j).fBIOPAC;

            Subject(i).Run(j).trigSamples = correct_trig_samples(original_trig_samples, fs);

        end
    
    end

    Run = Subject(i).Run;

    save(fullfile('Clean', sprintf('%s', Run(1).ID)), 'Run', '-v7.3')

end

%% EDA Analysis

downsample_factor = 500;

path = 'E:\NarraTivAS\MRI';

generate_trigs = false;

processing_opts = [0 20 .01 1];

EDA_batch_analysis(Subject, downsample_factor, path, generate_trigs, [], [], [], processing_opts);

%% PPG Peak Inspection

n_Subjects = length(Subject);

for i = 1:n_Subjects

    n_runs = size(Subject(i).Run, 2);

    subject_ID = Subject(i).Run(1).ID;

    PPG.signals = {Subject(i).Run(:).PPG};
    PPG.time = {Subject(i).Run(:).t_PPG};
    
    fs = Subject(i).Run(1).fs_PPG;
    
    PPG_Peak_Inspection(subject_ID, [], PPG, fs);

end

%% Pulse Rate Variability Calculation

n_Subjects = length(Subject);

for i = 1:n_Subjects

    n_runs = length(Subject(i).Run);
            
    for k = 1:n_runs

       if ~isempty(Subject(i).Run(k).PPG)

            PPG.signal = Subject(i).Run(k).PPG;
            PPG.time = Subject(i).Run(k).t_PPG;
            PPG.fs = Subject(i).Run(k).fs_PPG;
                
            [PRV, PRV_time, PRV_fs] = PRV_gen(PPG);
                   
            Subject(i).Run(k).PRV = PRV;
            Subject(i).Run(k).t_PRV = PRV_time;
            Subject(i).Run(k).fs_PRV = PRV_fs;
               
        end
        
    end

    Run = Subject(i).Run;

    save(fullfile('Clean', sprintf('%s', Run(1).ID)), 'Run', '-v7.3')

end