%% Import Data

importData('N002', 'SFU');

%% Load Raw Datasets

family = 'N006'; % family code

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
path = 'E:\NarraTivAS\Therapy';

EDA_folder = 'EDA'; save_folder = [];
downsample_factor = 0; seg_size = 30; processing_opts = [0 30 .04 1];

EDA_batch_analysis(filt_Family, downsample_factor, path, EDA_folder, save_folder, true, seg_size, processing_opts);

%% Organize Ledalab results

path = 'E:\RitaCorreia_PhD\Synchrony\EDA_Results\180s_window';
family = 'N001';

organize_EDA(path, family);

%% Open EDA Features

family = 'N001'; % family code
load(fullfile('EDA_Features', sprintf('%s.mat', family)));