function importData(subject)

filesBIOPAC = dir(fullfile('Autismo', subject, 'BIOPAC', '\*.mat'));
filesBIOPAC([filesBIOPAC.isdir]) = [];
filesSIEMENS = dir(fullfile('Autismo', subject, 'MRI', filesep));
filesSIEMENS([filesSIEMENS.isdir]) = [];

for i = 1:3
    if i == 1
        pat = 'run1';
    elseif i == 2
        pat = 'run2';
    else 
        pat = 'run3';
    end

    filePULS = [];
    fileRESP = [];
    
    for j = 1:size(filesBIOPAC, 1)
        if contains(filesBIOPAC(j).name, pat)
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
    
    for k = 1:size(filesSIEMENS, 1)
        if contains(filesSIEMENS(k).name, pat) && contains(filesSIEMENS(k).name, 'puls')
            filePULS = fullfile('Autismo', subject, 'MRI', filesSIEMENS(k).name);
        elseif contains(filesSIEMENS(k).name, pat) && contains(filesSIEMENS(k).name, 'resp')
            fileRESP = fullfile('Autismo', subject, 'MRI', filesSIEMENS(k).name);
        end
    end

    if ~isempty(fileRESP) || ~isempty(filePULS)
        sqpar.Nscans = Nii_files_open(subject, i);
    end
    sqpar.Nscans = 637;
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

    %[PPG, RESP, tSIEMENS, ~] = tapas_physio_read_physlogfiles_siemens(...
     %   log_files, 'PPU');
    [PPG, RESP, tSIEMENS, ~] = tapas_physio_read_physlogfiles_siemens(log_files, 'PPU', verbose, 'sqpar', sqpar);

    if ~isempty(tSIEMENS)
        Run(i).fSIEMENS = 1/round(tSIEMENS(2), 4);
    else
        Run(i).fSIEMENS = [];
    end
    
    % if n_scans*Run(i).fSIEMENS > length(PPG)
    %     Run(i).PPG = [];
    % else
    %     Run(i).PPG = PPG(end-n_scans*Run(i).fSIEMENS:end);
    %     n_samples = length(Run(i).PPG);
    % end
    % 
    % if n_scans*Run(i).fSIEMENS > length(RESP)
    %     Run(i).RESP = [];
    % else
    %     Run(i).RESP = RESP(end-n_scans*Run(i).fSIEMENS:end);
    %     n_samples = length(Run(i).RESP);
    % end
    % 
    % if ~isempty(Run(i).PPG) || ~isempty(Run(i).RESP) 
    %     Run(i).tSIEMENS = (0:round(tSIEMENS(2), 4):(n_samples - 1)/Run(i).fSIEMENS)';
    % else
    %     Run(i).tSIEMENS = [];
    % end

    Run(i).ID = subject;
end

save(fullfile('Raw', sprintf('%s', subject)), 'Run', '-v7.3')
   
end