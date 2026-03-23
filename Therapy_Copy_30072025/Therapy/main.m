%% Import Data

importData('N010','S9');
%Código prt, código sessão (SFU --> S9)
%% Load Raw Datasets

family = 'N021'; % family code

files = dir(fullfile('Raw', family));
files([files.isdir]) = [];

for i = 1:length(files)

    data = load(fullfile('Raw', family, files(i).name));
    Session(i).contents = data.Session;
    Session(i).ID = files(i).name(1:end-4);

end

%% Preprocessing

preprocess(Session, 1);

%% Load Clean Datasets

family = 'N002'; % family code

load(fullfile('Clean', [family, '.mat']));

%% Display session data for visual inspection

display_session_data(filt_Family);

%% EDA batch analysis

% path = 'E:\NarraTivAS\Biossinais'; % Change path when changing PCs
% path = 'E:\RitaCorreia_PhD\Synchrony';
path = 'C:\NarraTivAS\Code\Therapy';

EDA_folder = 'EDA'; save_folder = [];
downsample_factor = 0; seg_size = 60; processing_opts = [0 60 .04 1];


EDA_batch_analysis(filt_Family, downsample_factor, path, EDA_folder, save_folder, true, seg_size, processing_opts);

%% Organize Ledalab results

path = 'C:\NarraTivAS\Code\Therapy\EDA_Results';

familys = {'N001', 'N002', 'N003', 'N006', 'N010', 'N012', 'N014', 'N015', 'N017', 'N019', 'N021'};
family = familys{11};

organize_EDA(path, family);

%% Open EDA Features

family = ['N002']; % family code

load(fullfile('EDA_Features', sprintf('%s.mat', family)));

%% Calculate Physiological Change

ID_session_1 = 'S1';
ID_session_2 = 'S8';

physiological_change(Family, ID_session_1, ID_session_2)

%% Create .xlxs file with physiological change values

path = 'C:\NarraTivAS\Code\Therapy\EDA_Change';

concat_physio_change(path)

%% PHYSIOLOGICAL SYNCHRONY

% Windowed Cross-Correlation

signal = 'session_phasic';
win_size = 30;
win_overlap = 0.5;

cross_correlation_analysis(Family, signal, win_size, overlap);