<?php
// Contact form handler. Sends the enquiry to info@nybblex.com. No data is stored.
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
function out($code, $ok) { http_response_code($code); echo json_encode(['ok' => $ok]); exit; }
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') out(405, false);
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '' && !preg_match('#^https://(www\.)?nybblex\.com$#', $origin)) out(403, false);
if (!empty($_POST['website2'])) out(200, true); // honeypot: bots fill this

function field($k, $max) { $v = $_POST[$k] ?? ''; return is_string($v) ? mb_substr(trim($v), 0, $max) : ''; }
function line($v) { return str_replace(["\r", "\n"], ' ', $v); }
$name = line(field('name', 100));
$email = line(field('email', 150));
$phone = line(field('phone', 40));
$company = line(field('company', 150));
$package = line(field('package', 80));
$message = field('message', 4000);
if ($name === '' || $message === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) out(422, false);

// at most 5 messages per hour from one address
$f = sys_get_temp_dir() . '/nyb_' . hash('sha256', $_SERVER['REMOTE_ADDR'] ?? '');
$hits = array_filter(@file($f, FILE_IGNORE_NEW_LINES) ?: [], function ($t) { return $t > time() - 3600; });
if (count($hits) >= 5) out(429, false);
$hits[] = time();
@file_put_contents($f, implode("\n", $hits), LOCK_EX);

$body = "Name: $name\nEmail: $email\nPhone: $phone\nCompany / website: $company\nInterested in: $package\n\n$message\n";
$headers = "From: Nybblex Website <info@nybblex.com>\r\nReply-To: $email\r\nContent-Type: text/plain; charset=UTF-8";
$sent = mail('info@nybblex.com', '=?UTF-8?B?' . base64_encode("Website request: $package") . '?=', $body, $headers, '-finfo@nybblex.com');
out($sent ? 200 : 500, (bool) $sent);
