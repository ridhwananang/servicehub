<?php

namespace Database\Seeders;

use App\Models\User;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\Hash;

class DatabaseSeeder extends Seeder
{
    /**
     * Seed the application's database.
     */
    public function run(): void
    {
        User::updateOrCreate(
            ['email' => 'admin@aquosplatinum.com'],
            [
                'name' => 'Riski Awan Samudera',
                'role' => 'admin',
                'password' => Hash::make('RiskiAwan123!'),
                'email_verified_at' => now(),
            ]
        );

        $this->call([
            ServiceTicketSeeder::class,
        ]);
    }
}
