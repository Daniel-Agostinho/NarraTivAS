%% Data Import
close all; clear; clc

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

    endg
