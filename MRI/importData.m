function importData(subject, visit)
%% Import NarraTivAS MRI data
%
% INPUTS:
%
% subject = Subject's ID
% visit = Visit's code {'pre' or 'pos'}

filesBIOPAC = dir(fullfile('Autismo', subject, 'BIOPAC', '\*.mat'));
filesBIOPAC([filesBIOPAC.isdir]) = [];
filesSIEMENS = dir(fullfile('Autismo', subject, 'MRI', filesep));
filesSIEMENS([filesSIEMENS.isdir]) = [];

for i = 1:3
    if i == 1
        run = 'run1';
    elseif i == 2
        run = 'run2';
    else 
        run = 'run3';
    end

    filePULS = [];
    fileRESP = [];
    
    for j = 1:size(filesBIOPAC, 1)
        if contains(filesBIOPAC(j).name, run, 'IgnoreCase', true)
            acq = load(fullfile('Autismo', subject, 'BIOPAC', filesBIOPAC(j).name));
            break
        end
    end
    
    if exist('acq', 'var')
        trigger_data = double(acq.data(:, end-7:end-1) > 0);
        mask = [2^6 2^5 2^4 2^3 2^2 2^1 2^0]; 
        trig = trigger_data * mask';
        d = [true; diff(trig) ~= 0; true];
        n = diff(find(d));
        Y = repelem(n, n);
        trig(Y == 1) = 0;
        idx = trig(1:end-1) == trig(2:end);
        trig([true ; idx]) = 0;
        
        % Find correct BIOPAC channels
        
        labels = cellstr(acq.labels);
        
        EDA = find(contains(labels, 'GSR'));
        HR = find(contains(labels, 'BPM'));       
        
        Run(i).HR = acq.data(:, HR); Run(i).EDA = acq.data(:, EDA);
        [Run(i).trigSamples, ~, Run(i).Trig] = find(trig); Run(i).fBIOPAC = 1/(acq.isi/1000);
        
        Run(i).tBIOPAC = (((1:size(Run(i).EDA, 1))/Run(i).fBIOPAC)') - 1/Run(i).fBIOPAC;

        Run(i).trigLocs = Run(i).tBIOPAC(Run(i).trigSamples);

        if strcmp(subject, 'N001') % Due to problems with the acquisition 
            % setup, the first subject's EDA was lost
            
            Run(i).EDA = [];
        
        end
        
        clear acq
    end

    % Get physiological data using PhysIO
    
    for k = 1:size(filesSIEMENS, 1)
        if contains(filesSIEMENS(k).name, run) && contains(filesSIEMENS(k).name, 'puls')
            filePULS = fullfile('Autismo', subject, 'MRI', filesSIEMENS(k).name);
        elseif contains(filesSIEMENS(k).name, run) && contains(filesSIEMENS(k).name, 'resp')
            fileRESP = fullfile('Autismo', subject, 'MRI', filesSIEMENS(k).name);
        end
    end

    sqpar.Nscans = get_number_scans(subject, visit, run);
    sqpar.TR = 1;
    log_files.cardiac = filePULS;
    log_files.respiration = fileRESP;
    log_files.sampling_interval = 2.5e-3;
    log_files.relative_start_acquisition = [];
    log_files.scan_timing = [];
    log_files.align_scan = 'last';

    verbose.level = 1;
    verbose.fig_handles = zeros(1, 0);
    verbose.process_log = cell(0, 1);

    [PPG, RESP, tSIEMENS, ~] = tapas_physio_read_physlogfiles_siemens(log_files, 'PPU', verbose, 'sqpar', sqpar);
    
    Run(i).RESP = RESP(tSIEMENS >= 0);

    Run(i).PPG = PPG(tSIEMENS >= 0);

    Run(i).tSIEMENS = tSIEMENS(tSIEMENS >= 0);

    if ~isempty(Run(i).tSIEMENS)
        
        Run(i).fSIEMENS = 1/(Run(i).tSIEMENS(2) - Run(i).tSIEMENS(1));
    
    else
        
        Run(i).fSIEMENS = NaN;
    
    end

    Run(i).ID = subject;
end

if not(isfolder('Raw'))
    mkdir(fullfile('Raw'));
end

save(fullfile('Raw', sprintf('%s', subject)), 'Run', '-v7.3')
   
end

function n_scans = get_number_scans(subject, visit, run)

    scans_table = readtable('n_scans.xlsx');

    file_name = [subject, '_', visit, '_', run];

    idx = find(contains(scans_table.file_name, file_name));

    n_scans = scans_table.n_scans(idx);

end