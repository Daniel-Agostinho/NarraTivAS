%% Import Data
importData('N001', 'S5');

%% Load Raw Datasets

family = 'N001'; % family code

files = dir(fullfile('Raw', family));
files([files.isdir]) = [];

for i = 1:length(files)
    data = load(fullfile('Raw', family, files(i).name));
    F(i).Data = data.Session;
    F(i).ID = files(i).name(1:end-4);
end

%% EDA batch analysis

path = 'E:\NarraTivAS\Biossinais'; % Change path when changing PCs
downsample_factor = 10; seg_size = 5; processing_opts = [0 5 .01 1];

EDA_batch_analysis(F, downsample_factor, path, true, seg_size, processing_opts)

%% Open EDA Features

family = 'N001'; % family code
load(fullfile('EDA_Features', sprintf('%s.mat', family)));