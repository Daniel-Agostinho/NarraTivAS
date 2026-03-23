function importData(family, session)
%%
% family - family code
% session - session number (folder name)
%%

files = dir(fullfile('Families',family, session));
files([files.isdir]) = [];

trigger_log_file = fullfile("Families", family, session, 'log', 'Log.txt');

parameters_file = fullfile("Families", family, session, 'log', 'session_parameters.json');

[Session.trigger_codes, Session.trigger_times] = readlogs(trigger_log_file);

if isfile(parameters_file)
    
    Session.fs = get_parameters(parameters_file);

end

for i = 1:size(files,1)

    data = readtable(fullfile('Families',family, session, files(i).name));
    Session.Data(i).EDA = data.EDA;

    if ~isfield(Session, 'fs')

        initial_time = Session.trigger_times(strcmp(Session.trigger_codes, '0'));
        final_time = Session.trigger_times(strcmp(Session.trigger_codes, '2'));
    
        elapsed_time = final_time - initial_time;
        elapsed_time = seconds(elapsed_time);
    
        fs = size(data, 1)/elapsed_time;
        fs = round(fs);

        Session.fs = fs;

    end
    
    Session.Data(i).t = linspace(0, length(data.EDA)/Session.fs, length(data.EDA));
    Session.Data(i).ID = upper(files(i).name(1:end-4));

end

if not(isfolder(fullfile('Raw', family)))
    cd Raw\
    mkdir(family);
    cd ../
 end
save(fullfile('Raw', family, sprintf('%s_%s', family, session)), 'Session', '-v7.3')
   
end

function [trigger_ids, trigger_times] = readlogs(log_file)
%% Read trigger logfiles
%
% INPUTS:
%
% log_file = Log file name
%
% OUTPUTS:
%
% trigger_ids = Trigger codes
% trigger_times = Trigger timestamps

opts = detectImportOptions(log_file, "ExpectedNumVariables", 2);
opts.Delimiter = ": ";
opts.VariableTypes = {'duration', 'string'};

log = readtable(log_file, opts);

trigger_ids = log.Var2;
trigger_times = log.Var1;

end

function [sampling_rate] = get_parameters(parameters_file)
%% Read json and extract acquision sampling rate
%
% INPUTS:
%
% parameters_file = Full parameters file name
%
% OUTPUTS:
%
% sampling_rate = Acquisition sampling rate

fid = fopen(parameters_file);
raw = fread(fid, inf);
str = char(raw');
fclose(fid);
parameters = jsondecode(str);

sampling_rate = parameters.sampling_rate;

end