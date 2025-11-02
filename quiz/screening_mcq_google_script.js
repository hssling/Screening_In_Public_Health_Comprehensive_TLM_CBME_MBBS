// Google Apps Script for Screening Tests MCQ Quiz
// This script creates a Google Form with multiple choice questions on screening tests

function createScreeningQuizForm() {
  // Create a new Google Form
  const form = FormApp.create('Screening Tests Knowledge Assessment - MBBS 3rd Year');

  // Set form description
  form.setDescription('Test your understanding of screening tests concepts. This quiz covers principles, applications, and evaluation of screening programs.');

  // Add questions
  addQuestion1(form);
  addQuestion2(form);
  addQuestion3(form);
  addQuestion4(form);
  addQuestion5(form);
  addQuestion6(form);
  addQuestion7(form);
  addQuestion8(form);
  addQuestion9(form);
  addQuestion10(form);
  addQuestion11(form);
  addQuestion12(form);
  addQuestion13(form);
  addQuestion14(form);
  addQuestion15(form);

  // Set form settings
  form.setIsQuiz(true);
  form.setProgressBar(true);
  form.setShowLinkToRespondAgain(false);

  // Get the form URL
  const formUrl = form.getPublishedUrl();
  Logger.log('Form created: ' + formUrl);

  return formUrl;
}

function addQuestion1(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('What is the main difference between screening and diagnosis?')
    .setChoices([
      item.createChoice('Screening uses expensive tests while diagnosis uses cheap tests', false),
      item.createChoice('Screening is applied to asymptomatic individuals while diagnosis is for symptomatic individuals', true),
      item.createChoice('Screening requires hospitalization while diagnosis is outpatient', false),
      item.createChoice('Screening is for children only while diagnosis is for adults', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion2(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('Which of the following is NOT a Wilson and Jungner criterion for screening?')
    .setChoices([
      item.createChoice('The condition should be an important health problem', false),
      item.createChoice('There should be a suitable test available', false),
      item.createChoice('The screening should be mandatory for all citizens', true),
      item.createChoice('Facilities for diagnosis and treatment should be available', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion3(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('What does sensitivity measure?')
    .setChoices([
      item.createChoice('The proportion of people with disease who test positive', true),
      item.createChoice('The proportion of people without disease who test negative', false),
      item.createChoice('The probability that a positive test indicates disease', false),
      item.createChoice('The probability that a negative test indicates no disease', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion4(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('Which statement about predictive values is correct?')
    .setChoices([
      item.createChoice('PPV and NPV depend only on test sensitivity and specificity', false),
      item.createChoice('PPV is always higher than NPV', false),
      item.createChoice('PPV and NPV depend on disease prevalence', true),
      item.createChoice('PPV equals sensitivity in all cases', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion5(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('What is lead time bias in screening evaluation?')
    .setChoices([
      item.createChoice('Screening detects more false positives', false),
      item.createChoice('Screening appears to prolong survival by detecting disease earlier', true),
      item.createChoice('Screening misses aggressive tumors', false),
      item.createChoice('Screening costs more than treatment', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion6(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('What is overdiagnosis in screening?')
    .setChoices([
      item.createChoice('Detection of cancers that would never cause symptoms', true),
      item.createChoice('Failure to detect aggressive cancers', false),
      item.createChoice('False positive test results', false),
      item.createChoice('Detection of benign conditions', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion7(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('Which cancer screening has the strongest evidence of mortality reduction?')
    .setChoices([
      item.createChoice('Prostate cancer (PSA testing)', false),
      item.createChoice('Breast cancer (mammography)', false),
      item.createChoice('Lung cancer (low-dose CT)', false),
      item.createChoice('Cervical cancer (Pap smear)', true)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion8(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('Which screening test type is most suitable for mass population screening?')
    .setChoices([
      item.createChoice('MRI scans', false),
      item.createChoice('Genetic sequencing', false),
      item.createChoice('Colonoscopy', false),
      item.createChoice('Blood pressure measurement', true)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion9(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('What is the main advantage of cluster randomized trials in screening evaluation?')
    .setChoices([
      item.createChoice('They are cheaper than individual RCTs', false),
      item.createChoice('They reduce contamination between intervention and control groups', true),
      item.createChoice('They require smaller sample sizes', false),
      item.createChoice('They are easier to blind', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion10(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('Which emerging technology shows promise for personalized screening?')
    .setChoices([
      item.createChoice('Traditional X-rays', false),
      item.createChoice('Manual blood pressure cuffs', false),
      item.createChoice('Polygenic risk scores', true),
      item.createChoice('Paper questionnaires', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion11(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('What is the typical range of overdiagnosis in breast cancer screening?')
    .setChoices([
      item.createChoice('1-5%', false),
      item.createChoice('10-20%', false),
      item.createChoice('20-50%', true),
      item.createChoice('60-80%', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion12(form) {
  const item = form.addCheckboxItem();
  item.setTitle('Which of the following are types of screening tests? (Select all that apply)')
    .setChoices([
      item.createChoice('Laboratory tests', true),
      item.createChoice('Imaging studies', true),
      item.createChoice('Physical examination', true),
      item.createChoice('Genetic screening', true),
      item.createChoice('Surgical procedures', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion13(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('What is the primary goal of secondary prevention?')
    .setChoices([
      item.createChoice('Preventing risk factors', false),
      item.createChoice('Early detection and treatment (screening)', true),
      item.createChoice('Reducing complications of established disease', false),
      item.createChoice('Promoting healthy lifestyles', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion14(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('Which cardiovascular screening is recommended for all adults aged 18+?')
    .setChoices([
      item.createChoice('Coronary angiography', false),
      item.createChoice('Stress echocardiography', false),
      item.createChoice('Blood pressure measurement', true),
      item.createChoice('Carotid artery stenting', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

function addQuestion15(form) {
  const item = form.addMultipleChoiceItem();
  item.setTitle('What is the main ethical concern with genetic screening?')
    .setChoices([
      item.createChoice('High cost', false),
      item.createChoice('Privacy and discrimination', true),
      item.createChoice('Technical complexity', false),
      item.createChoice('Limited availability', false)
    ])
    .setPoints(1)
    .setRequired(true);
}

// Function to get quiz results summary
function getQuizResults() {
  const form = FormApp.getActiveForm();
  const responses = form.getResponses();

  Logger.log('Total responses: ' + responses.length);

  // Analyze responses
  let totalScore = 0;
  let maxScore = 0;

  responses.forEach(response => {
    const itemResponses = response.getItemResponses();
    itemResponses.forEach(itemResponse => {
      const score = itemResponse.getScore();
      totalScore += score || 0;
      maxScore += itemResponse.getItem().getPoints() || 0;
    });
  });

  const averageScore = responses.length > 0 ? (totalScore / responses.length) : 0;
  const averagePercentage = maxScore > 0 ? (averageScore / maxScore) * 100 : 0;

  Logger.log('Average score: ' + averageScore.toFixed(2) + '/' + maxScore + ' (' + averagePercentage.toFixed(1) + '%)');

  return {
    totalResponses: responses.length,
    averageScore: averageScore.toFixed(2),
    maxScore: maxScore,
    averagePercentage: averagePercentage.toFixed(1)
  };
}

// Function to export results to Google Sheet
function exportResultsToSheet() {
  const form = FormApp.getActiveForm();
  const responses = form.getResponses();

  // Create or get spreadsheet
  const spreadsheetName = 'Screening Quiz Results';
  let spreadsheet = SpreadsheetApp.getActiveSpreadsheet();

  if (!spreadsheet) {
    spreadsheet = SpreadsheetApp.create(spreadsheetName);
  }

  let sheet = spreadsheet.getSheetByName('Results');
  if (!sheet) {
    sheet = spreadsheet.insertSheet('Results');
  }

  // Clear existing data
  sheet.clear();

  // Add headers
  const headers = ['Timestamp', 'Email', 'Score'];
  const questions = form.getItems();
  questions.forEach(item => {
    headers.push(item.getTitle());
  });
  sheet.appendRow(headers);

  // Add response data
  responses.forEach(response => {
    const row = [
      response.getTimestamp(),
      response.getRespondentEmail() || 'Anonymous'
    ];

    let totalScore = 0;
    const itemResponses = response.getItemResponses();

    itemResponses.forEach(itemResponse => {
      const score = itemResponse.getScore() || 0;
      totalScore += score;
      row.push(itemResponse.getResponse());
    });

    row.splice(2, 0, totalScore); // Insert score after email
    sheet.appendRow(row);
  });

  Logger.log('Results exported to: ' + spreadsheet.getUrl());
  return spreadsheet.getUrl();
}

// Menu function for Google Sheets
function onOpen() {
  const ui = SpreadsheetApp.getUi();
  ui.createMenu('Screening Quiz')
    .addItem('Create Quiz Form', 'createScreeningQuizForm')
    .addItem('Get Results Summary', 'getQuizResults')
    .addItem('Export Results to Sheet', 'exportResultsToSheet')
    .addToUi();
}
